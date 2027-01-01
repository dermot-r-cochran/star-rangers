// The last commit time of every file under a folder, from one `git log` pass.
//
// It answers, for each file, exactly what
//   git log -1 --format=%cI -- <file>
// answers, without a process per file (src/_data/latestLore.js ran one for
// every lore page, which was nearly all of a local build's time).
//
// "The newest commit that lists the file" is not that answer. A plain
// `git log --name-only` prints nothing for a merge, and it lists commits on
// side branches whose change a merge then discarded. `git log -- <file>`
// walks the history instead: at each commit, if any parent holds the same
// version of the file, it follows the first such parent and ignores the rest;
// the first commit that differs from all its parents is the answer. So this
// reads the whole graph once, with the files that differ from each parent,
// and takes that same walk for each file.
const { execFileSync } = require("child_process");

const GIT_ARGS = [
  "-c", "core.quotePath=false",
  "-c", "log.showRoot=true",       // a root (or a shallow clone's edge) lists its files
  "-c", "log.showSignature=false",
  "log",
  "--full-history", "--sparse",    // every commit, so the walk has no gaps
  "--format=raw", "--parents", "--no-abbrev-commit", "--no-decorate", "--no-notes", "--no-color",
  "-m", "--name-only",             // one file list per parent of a merge
  "--no-renames",                  // a rename is a new file to `git log -- <file>`
  "--relative"                     // paths relative to cwd
];

// commit hash -> { time, parents, changed: Map(parent hash or "" -> Set(file)) }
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
      files = new Set();
      commit.changed.set(from || commit.parents[0] || "", files);
      continue;
    }
    if (!commit || !line || line.startsWith(" ")) continue; // message lines are indented
    const committer = /^committer .* (-?\d+) [+-]\d{4}$/.exec(line);
    if (committer) {
      commit.time = Number(committer[1]) * 1000;
    } else if (!/^(tree|parent|author|encoding|gpgsig|gpgsig-sha256|mergetag|HG:\S+) /.test(line)) {
      files.add(line);
    }
  }
  return { head, commits };
}

function lastCommitTime({ head, commits }, file) {
  let hash = head;
  while (hash) {
    const commit = commits.get(hash);
    if (!commit) return null;
    const differs = (parent) => {
      const files = commit.changed.get(parent);
      return Boolean(files && files.has(file));
    };
    if (!commit.parents.length) return differs("") ? commit.time : null;
    const same = commit.parents.find((parent) => !differs(parent));
    if (!same) return commit.time;
    hash = same;
  }
  return null;
}

// Returns a function: file (relative to cwd, forward slashes) -> Date, or null
// for a file with no history. Every file is null when git is missing or fails.
function lastCommitDates(cwd, folder) {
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
    const time = lastCommitTime(log, file);
    return time === null ? null : new Date(time);
  };
}

module.exports = { lastCommitDates };
