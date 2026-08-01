const fs = require('fs');
const html = fs.readFileSync('git-cheatsheet.html', 'utf8');

// Find all focusable elements or interactive elements without tabindex or with tabindex=-1
const buttons = html.match(/<button[^>]*>/g);
console.log("Buttons:", buttons);

const anchors = html.match(/<a [^>]*>/g);
console.log("Anchors:", anchors);

const inputs = html.match(/<input[^>]*>/g);
console.log("Inputs:", inputs);
