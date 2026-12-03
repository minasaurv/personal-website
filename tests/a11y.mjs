import { chromium } from "playwright";
import AxeBuilder from "@axe-core/playwright";

const browser = await chromium.launch({ headless: true });
const paths = ["/", "/projects/", "/missing-page/"];
const viewports = [
  { width: 1280, height: 720 },
  { width: 320, height: 568 },
];

let violationsFound = 0;

for (const viewport of viewports) {
  for (const path of paths) {
    const context = await browser.newContext({ viewport });
    const page = await context.newPage();
    await page.goto(`http://127.0.0.1:8000${path}`, { waitUntil: "networkidle" });
    const results = await new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]).analyze();

    console.log(`${viewport.width}px ${path}: ${results.violations.length} violation(s)`);
    for (const violation of results.violations) {
      violationsFound += 1;
      console.log(`- ${violation.id}: ${violation.help}`);
      for (const node of violation.nodes) {
        console.log(`  ${node.target.join(", ")}: ${node.failureSummary}`);
      }
    }

    await context.close();
  }
}

await browser.close();
process.exitCode = violationsFound > 0 ? 1 : 0;
