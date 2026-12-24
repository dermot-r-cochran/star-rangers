// Config for the optional page counter (GoatCounter, https://www.goatcounter.com),
// read by src/_includes/counter.njk and the About page.
//
// OFF unless the build sets GOATCOUNTER_CODE, the account name in
// https://<code>.goatcounter.com. Only .github/workflows/deploy.yml passes it,
// from a repository variable of the same name, so only the GitHub Pages build
// of fianilchruinne.com can count. The cPanel editions never do: nothing in
// scripts/cpanel-deploy.sh exports it, and their Content-Security-Policy
// (src/static/.htaccess) would block the script. A fork does not inherit
// repository variables, so a fork never counts into this account.
//
// The script is GoatCounter's pinned version 5 with its published integrity
// hash: if the file ever changed, browsers would refuse to run it. To move to
// a newer version, take both lines from
// https://www.goatcounter.com/help/countjs-versions
const SCRIPT = "https://gc.zgo.at/count.v5.js";
const INTEGRITY = "sha384-atnOLvQb9t+jTSipvd75X2yginT4PjVbqDdlJAmxMm+wYElFmeR6EmLP5bYeoRVQ";

module.exports = function () {
  const code = String(process.env.GOATCOUNTER_CODE || "").trim().toLowerCase();
  if (!code) return { enabled: false };
  // Fail the build rather than publish a counter that silently counts nothing.
  if (!/^[a-z0-9][a-z0-9-]*$/.test(code)) {
    throw new Error(
      `GOATCOUNTER_CODE must be the account name alone (letters, digits, hyphens), not "${code}"`
    );
  }
  return {
    enabled: true,
    endpoint: `https://${code}.goatcounter.com/count`,
    script: SCRIPT,
    integrity: INTEGRITY
  };
};
