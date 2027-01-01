// When each file under a folder was added, from one `git log` pass.
//
// An edit to an old page does not make it new, so this is the commit that
// added the file, not the last one to touch it (src/_data/latestLore.js picks
// the homepage's "Newest" by it). A process per file was nearly all of a local
// build's time, hence the single pass.
//
// "The newest commit that lists the file as added" is not quite the answer: a
// plain `git log --name-status` prints nothing for a merge, and it lists
// commits on side branches that a merge then discarded. So this reads the
// whole graph once, with the files that differ from each parent, and walks
// back from HEAD for each file: to a parent that holds the same version where
// there is one, else to a parent that holds any version, until a commit none
// of whose parents has the file.
const { execFileSync } = require("child_process");

const GIT_ARGS = [
  "-c", "core.quotePath=false",
  "-c", "log.showRoot=true",       // a root (or a shallow clone's edge) lists its files
  "-c", "log.showSignature=false",
  "log",
  "--full-history", "--sparse",    // every commit, so the walk has no gaps
  "--format=raw", "--parents", "--no-abbrev-commit", "--no-decorate", "--no-notes", "--no-color",
  "-m", "--name-status",           // one file list per parent of a merge
  "--no-renames",                  // a rename is a new file to `git log -- <file>`
  "--relative"                     // paths relative to cwd
];

// commit hash -> { time, parents, changed: Map(parent hash or "" -> Map(file -> status letter)) }
// A parent missing from `changed` has the same version of every file.
function parseLog(out) {
  const commits = new Map();
  let head = null;
  let commit = null;
  let files = null;
  for (const line of out.split("\n")) {
    const header = /^commit ([0-9a-f]+)((?: [0-9a-f]+)*)(?: \(from ([0-9a-f]+)\))?$/.exec(line);
    if (header) {
      const [, hash, parentList, from] = header;
      if (!head) head = hash;
      commit = commits.get(hash);
      if (!commit) {
        commit = { time: null, parents: parentList.split(" ").filter(Boolean), changed: new Map() };
        commits.set(hash, commit);
      }
      files = new Map();
      commit.changed.set(from || commit.parents[0] || "", files);
      continue;
    }
    if (!commit || !line || line.startsWith(" ")) continue; // message lines are indented
    const committer = /^committer .* (-?\d+) [+-]\d{4}$/.exec(line);
    if (committer) {
      commit.time = Number(committer[1]) * 1000;
    } else {
      const entry = /^([A-Z])\t(.+)$/.exec(line);
      if (entry) files.set(entry[2], entry[1]);
    }
  }
  return { head, commits };
}

function addedTime({ head, commits }, file) {
  let hash = head;
  while (hash) {
    const commit = commits.get(hash);
    if (!commit) return null;
    const status = (parent) => {
      const files = commit.changed.get(parent);
      return files && files.get(file);
    };
    if (!commit.parents.length) return status("") ? commit.time : null;
    const next = commit.parents.find((parent) => !status(parent))
      || commit.parents.find((parent) => status(parent) !== "A");
    if (!next) return commit.time;
    hash = next;
  }
  return null;
}

// Returns a function: file (relative to cwd, forward slashes) -> Date, or null
// for a file with no history. Every file is null when git is missing or fails.
function addedDates(cwd, folder) {
  let log;
  try {
    log = parseLog(execFileSync("git", [...GIT_ARGS, "--", folder], {
      cwd,
      encoding: "utf8",
      maxBuffer: 1024 * 1024 * 1024
    }));
  } catch {
    return () => null;
  }
  return (file) => {
    const time = addedTime(log, file);
    return time === null ? null : new Date(time);
  };
}

module.exports = { addedDates };
