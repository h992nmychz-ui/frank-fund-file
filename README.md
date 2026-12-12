# frank-fund-file

A Claude skill that builds a short, frank review paper for one investment fund, the way an adviser wants to see it before putting clients' money in.

It reports and asks. It never says buy, sell or hold.

See the example: [exempel-fondgenomgang.pdf](frank-fund-file/examples/exempel-fondgenomgang.pdf) (in Swedish, three pages).

## What the paper shows

- **A brief** of five or six plain sentences: return against index, risk, concentration, how closely the fund follows its market, and the cost.
- **A ten-year value line** drawn from the fund company's own prices, with the largest fall and its dates.
- **Fund against index** over 1, 3, 5 and 10 years, and year by year for ten years.
- **Risk** next to the index, and **the fee in money** next to an index fund.
- **How the managers pick companies**, who they are, and since when they have run the fund.
- **Top holdings joined by lines to their sectors**, so you see where the weight gathers.
- **Questions for the manager**, each one prompted by a number in the paper.
- **What is missing** from the fund company's material.

Every number carries its date and source.

## The checklist

The skill checks each paper against [27 points](frank-fund-file/references/checklist.md) that professional fund pickers look at: people, process, parent, performance, price and fit. The list is built from what Vanguard, Morningstar, Capital Group and the CFA Institute publish about their own methods.

## Install

**Claude Code**

Copy the `frank-fund-file` folder into `~/.claude/skills/`.

**Claude app or claude.ai**

Download this repo as a ZIP (the green **Code** button, then **Download ZIP**), unzip it, and zip the inner `frank-fund-file` folder on its own. In Claude, open **Customize**, then **Skills**, choose **Add**, then **Upload skill**, and add that ZIP.

Then ask: "Make a fund paper for [fund name]."

## Good to know

- It needs web access to read the fund company's pages and reports.
- Building the PDF needs Chrome and Python 3 on the machine. Without them you still get the HTML page.
- It is tuned for Swedish funds and writes in the reader's language.
- The example uses a real fund's public figures. It was not made by or with the fund company, and it has no logo or staff photos. Logos and photos belong to the fund company, so keep papers that include them private.
- The paper is a working document for a licensed adviser. It is not investment advice.

## Licence

MIT. The bundled Manrope font is under the SIL Open Font License (see `frank-fund-file/assets/fonts/OFL.txt`).
