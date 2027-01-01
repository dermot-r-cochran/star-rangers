"use strict";

// lib/last-commit-dates.js must answer what `git log -1 --format=%cI -- <file>`
// answers for every file, so each case here asks git that question too.

const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("fs");
const os = require("os");
const path = require("path");
const { execFileSync } = require("child_process");
const { lastCommitDates } = require("../lib/last-commit-dates");

const EMPTY_CONFIG = path.join(os.tmpdir(), "no-such-gitconfig");
const at = (day) => `2026-11-${String(day).padStart(2, "0")}T12:00:00+01:00`;

function tempDir(t) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "last-commit-dates-"));
  t.after(() => fs.rmSync(dir, { recursive: true, force: true }));
  return dir;
}

function git(cwd, args, day = 1) {
  return execFileSync("git", ["-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", "-c", "core.autocrlf=false", ...args], {
    cwd,
    encoding: "utf8",
    stdio: ["ignore", "pipe", "pipe"],
    env: { ...process.env, GIT_CONFIG_GLOBAL: EMPTY_CONFIG, GIT_AUTHOR_DATE: at(day), GIT_COMMITTER_DATE: at(day) }
  }).trim();
}

const write = (repo, name, text) => fs.writeFileSync(path.join(repo, "src/lore", name), text);

function commit(repo, day, files) {
  for (const [name, text] of Object.entries(files)) write(repo, name, text);
  git(repo, ["add", "-A"]);
  git(repo, ["commit", "-q", "-m", `day ${day}\n\ncommit abc\nsrc/lore/plain.md`], day);
}

// Ends in three merges: a clean one, one that resolves a conflict to a text
// neither side had, and one that throws the side branch's change away.
function makeRepo(t) {
  const repo = tempDir(t);
  git(repo, ["init", "-q", "-b", "main"]);
  fs.mkdirSync(path.join(repo, "src/lore/deep"), { recursive: true });
  commit(repo, 1, { "plain.md": "1\n", "conflict.md": "1\n", "dropped.md": "1\n", "old-name.md": "a\nb\nc\nd\n", "deep/fada é.md": "1\n" });
  commit(repo, 2, { "dropped.md": "2\n" });
  git(repo, ["checkout", "-q", "-b", "side", "HEAD~1"]);
  commit(repo, 3, { "side.md": "3\n" });
  commit(repo, 4, { "conflict.md": "side\n", "dropped.md": "side\n" });
  git(repo, ["checkout", "-q", "main"]);
  commit(repo, 5, { "conflict.md": "main\n" });
  git(repo, ["merge", "-q", "--no-commit", "-s", "ours", "side"]);
  write(repo, "side.md", "3\n");
  commit(repo, 6, { "conflict.md": "both\n" });
  git(repo, ["checkout", "-q", "-b", "clean"]);
  commit(repo, 7, { "deep/fada é.md": "7\n" });
  git(repo, ["checkout", "-q", "main"]);
  git(repo, ["merge", "-q", "--no-ff", "-m", "clean", "clean"], 8);
  git(repo, ["mv", "src/lore/old-name.md", "src/lore/new-name.md"]);
  commit(repo, 9, {});
  git(repo, ["commit", "-q", "--allow-empty", "-m", "touches nothing"], 10);
  return repo;
}

const FILES = ["plain.md", "conflict.md", "dropped.md", "side.md", "deep/fada é.md", "old-name.md", "new-name.md", "never.md"]
  .map((f) => `src/lore/${f}`);

function assertMatchesGit(repo) {
  const dateOf = lastCommitDates(repo, "src/lore");
  for (const file of FILES) {
    const expected = git(repo, ["log", "-1", "--format=%cI", "--", file]);
    assert.deepEqual(dateOf(file), expected ? new Date(expected) : null, file);
  }
  return dateOf;
}

test("one pass agrees with git log -1 for every file, merges and renames included", (t) => {
  const dateOf = assertMatchesGit(makeRepo(t));
  const day = (file) => dateOf(`src/lore/${file}`);
  assert.deepEqual(day("plain.md"), new Date(at(1)));
  assert.deepEqual(day("conflict.md"), new Date(at(6)), "a merge that wrote a new version counts");
  assert.deepEqual(day("dropped.md"), new Date(at(2)), "a side change the merge discarded does not");
  assert.deepEqual(day("side.md"), new Date(at(3)), "a clean merge is not the change");
  assert.deepEqual(day("deep/fada é.md"), new Date(at(7)));
  assert.deepEqual(day("new-name.md"), new Date(at(9)), "a rename is a new file");
});

test("a shallow clone dates older files at its edge, as git does", (t) => {
  const repo = makeRepo(t);
  const shallow = path.join(tempDir(t), "shallow");
  git(repo, ["clone", "-q", "--depth", "2", `file://${repo.split(path.sep).join("/").replace(/^(?!\/)/, "/")}`, shallow]);
  assert.equal(git(shallow, ["rev-parse", "--is-shallow-repository"]), "true");
  const dateOf = assertMatchesGit(shallow);
  assert.deepEqual(dateOf("src/lore/plain.md"), new Date(at(9)));
});

test("a file with no history has no date, committed or not", (t) => {
  const repo = makeRepo(t);
  write(repo, "never.md", "not committed\n");
  assert.equal(lastCommitDates(repo, "src/lore")("src/lore/never.md"), null);
});

test("no git on the machine: every file has no date", (t) => {
  const repo = makeRepo(t);
  const key = Object.keys(process.env).find((k) => k.toUpperCase() === "PATH");
  const saved = process.env[key];
  t.after(() => { process.env[key] = saved; });
  process.env[key] = tempDir(t);
  const dateOf = lastCommitDates(repo, "src/lore");
  process.env[key] = saved;
  assert.equal(dateOf("src/lore/plain.md"), null);
});
