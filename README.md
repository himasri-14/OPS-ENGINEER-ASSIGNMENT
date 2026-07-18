# AI Ops Engineer Assignment

This repository contains the QuickMove systems analysis, an interactive operations map, a static PDF companion, and the collaboration record used to create them.

## Open the interactive operations map

You need Node.js 22.13 or newer.

From the directory that contains `AI Ops Engineer Assignment`, run:

```bash
cd "AI Ops Engineer Assignment/quickmove-control-center"
npm install
npm run dev
```

Then open the local address printed in the terminal (normally `http://localhost:3000`) in a browser. The `npm install` step is only needed the first time or after dependencies change.

## Open the PDF companion

Open [quickmove-operations-map.pdf](output/pdf/quickmove-operations-map.pdf) in any PDF reader. It is a static, print-friendly companion to the interactive map; it does not require Node.js.

## Key artifacts

- [Problem inventory](analysis/01-problem-inventory.md)
- [Visualization build log](analysis/02-visualization-build-log.md)
- [Interactive map source](quickmove-control-center/)
- [Working RFQ automation](quickmove-rfq-automation/)
- [Prompt and response log](prompts.md)
