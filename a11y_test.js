const fs = require('fs');
const jsdom = require("jsdom");
const { JSDOM } = jsdom;

const html = fs.readFileSync('git-cheatsheet.html', 'utf8');
const dom = new JSDOM(html);
const document = dom.window.document;

console.log("Checking for 'skip-link'...");
const skipLink = document.querySelector('.skip-link');
console.log("Skip link exists:", !!skipLink, skipLink ? skipLink.outerHTML : "");

console.log("\nChecking main content tabindex...");
const main = document.getElementById('main');
console.log("Main element exists:", !!main, main ? `tabindex: ${main.getAttribute('tabindex')}` : "");

console.log("\nChecking scroll functions...");
const scripts = Array.from(document.querySelectorAll('script')).map(s => s.textContent);
const mainScript = scripts.join('\n');
if (mainScript.includes('mainEl.focus({ preventScroll: true });')) {
  console.log("scrollTopMain focuses main: true");
} else {
  console.log("scrollTopMain focuses main: false");
}
