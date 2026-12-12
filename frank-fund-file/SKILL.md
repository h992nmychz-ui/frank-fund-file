---
name: frank-fund-file
description: Builds a short, structured review paper for one investment fund, the way an adviser would want to see it when weighing a fund for clients. Bottom line first, then key facts, return against index, the worst fall, risk and concentration, the managers with photos and background, the latest buys and sells, top holdings, what the fee costs in money, and questions to ask the manager. Every number carries its date and source. Use when someone asks for a fund review, fund overview, fund paper, fund one-pager, fund comparison, or says "look at this fund", "what should I know about fund X", or is preparing for a meeting with a fund manager.
---

# Frank fund file

An adviser browsing a fund wants five answers fast: what it is, what it costs, how it has done against its index, how badly it can fall, and who runs it. This skill gives those in the same order every time, on two or three A4 pages, so two funds can be laid side by side.

It reports and asks. It never says buy, sell or hold. The adviser decides.

## The process

1. **Find the fund's own pages first.** The fund company's fund page, the latest monthly report, the fact sheet (KID or faktablad), and the half-year or annual report. These are the primary sources. Use a comparison site only for what the fund company does not publish, and say so.
2. **Read all pages of the monthly report.** Key ratios, holdings and sector weights usually sit on page 2 or 3, not page 1.
3. **Fill the data sheet** (see below). A field you cannot find stays empty and goes on the "not found" list. Never estimate a figure.
4. **Write the brief last but place it first.** One running paragraph, see "The brief".
5. **Write the questions for the manager.** Each one must come from a number in the paper (see "Questions").
6. **Build the paper** from `assets/template.html`. Write it in the reader's language. Check that every number in the paper matches the source, then make the PDF.

## The data sheet

| Block | Fields | Usual source |
|---|---|---|
| Identity | name, share class, ISIN, start date, fund company, benchmark, SFDR article | fund page, fact sheet |
| Cost | management fee, ongoing charge, transaction costs, performance fee if any | fact sheet |
| Size | assets under management, minimum investment, trading frequency | monthly report |
| Return | fund and index: 1 month, year to date, 1, 3, 5, 10 years, and each of the last 10 calendar years | monthly report |
| Risk | risk class (1 to 7), standard deviation of fund and index, tracking error, beta, Sharpe, worst calendar year, worst fall from a peak if published | monthly report, fact sheet |
| Concentration | number of holdings, weight of the top 10, largest sector, country split, cash | monthly report |
| Holdings | top 10 with weights, and the date they apply to | monthly report |
| Latest trades | what was increased and reduced last month, with the manager's stated reason if given | monthly report text |
| Team | each manager: name, role, photo, on the fund since, at the firm since, background, other funds they run | staff pages |

## What to work out yourself

Only simple arithmetic on published figures, and show the sum:

- **Fee in money.** Ongoing charge times a round amount: 1.67% on 1,000,000 kr is 16,700 kr a year.
- **Fund minus index** for each period, in percentage points.
- **Top 10 weight and largest sector** as plain statements: "the ten largest holdings are 57% of the fund".

Do not compute a Sharpe ratio or an annualised return yourself, and never read numbers off a picture of a chart. Use the published figure or leave it out. The one exception is the largest fall, which `scripts/chart.py` works out from the fund company's own value series.

## Questions for the manager

Four to six questions. Each names the number that prompted it. Good triggers:

- A period where the fund trails its index after fees.
- A risk figure higher than the index (standard deviation, beta above 1).
- High concentration: top 10 above about 50%, or one sector above about 40%.
- A large fund in small companies: how long would it take to sell a holding?
- A manager change, or a manager who runs several funds.
- A figure that looks odd, such as a turnover of 0.0.
- Last month's trades: why these, why now?

## Writing rules

- Bottom line first, in the whole paper and in each section.
- Short sentences. Plain words. Explain a ratio in a few words the first time: "tracking error (how far the fund strays from its index)".
- Every table says which date its numbers apply to. Holdings are often a month older than returns.
- Returns are shown after fees, next to the index, never alone.
- Lead with the downside: the worst year comes before the best.
- No em dashes. Bold for emphasis, no italics.
- No recommendation and no forecast. No "attractive", "strong", "solid". State the number.

## Where the facts usually are (Swedish funds)

- Monthly report: returns, key ratios, top holdings, sectors, latest trades.
- Faktablad (PRIIP KID): the idea and how companies are chosen, exact costs, performance fee, who owns the fund company.
- "Tidigare resultat" PDF: fund and index for each of the last 10 calendar years. Count how many years the fund won, and look at the years the index fell.
- Informationsbroschyr: tracking error per year for 10 years (shows if the fund has changed character), board and owner.
- Fund page: manager start dates on the fund and the daily value series.
- A platform page (Nordnet, Avanza) for the fee of an index fund in the same market. Name the fund and say if it follows a different index.

## The checklist

Before handing over, go through `references/checklist.md` line by line. It lists what professional fund pickers check (people, process, parent, performance, price, fit). Every line ends as a fact in the paper, a question for the manager, or a line under "Saknas". If the adviser shares which funds they already use, add overlap and correlation with those.

## The look

Plain, like a research note someone typed with care. The template (`assets/template.html`, Manrope font in `assets/fonts`) sets it:

- One font, black text, thin grey rules. No coloured boxes, no bars, no icons, one chart only: the value line.
- The opening paragraph has no label. It is the brief, so it does not need to be called one.
- Headings say the finding ("Fonden svänger mer än sitt index"), not the topic ("Risk"). Use a plain topic heading only for lists, such as the managers.
- Tables carry the numbers. No colour for plus and minus.
- Two or three A4 pages, each ending cleanly. Page 1 holds the brief, key numbers, the graph and the return tables. If it runs over, shorten notes before shrinking the type.
- Look at the built pages before handing over.

## The brief

The paper opens with one running paragraph of five or six plain sentences, no heading, no bullets and no bold labels. It reads like someone telling a colleague about the fund, and it covers, in this order: return against index over 5 and 10 years and how many of 10 calendar years the fund won; how much it swings and its largest fall; how concentrated it is and in which sector; how closely it follows its market and what that means for someone who already owns that market; the yearly cost and the gap in kronor to an index fund.

If only beta and total risk are published, correlation = beta x index risk / fund risk. Show the sum in a note under the risk table. Keep the type only slightly larger than body text.

## Holdings and sectors

No colours. The top holdings sit on the left and the sectors on the right, joined by thin grey lines from each holding to its sector, so the reader sees at a glance where the weight gathers. Put the holdings and sectors in a small JSON file and run `scripts/links.py data.json > links.svg`, then paste the SVG inline in the page (inline, so it uses the page font).

If the fund company does not give a sector per holding, assign it yourself, say so in the note, and tell the user which ones you were unsure of.

## Sign-off

The last line is "Sammanställd av" plus the name of the person who made the paper. Use the user's own name if you know it, ask once if you do not, and leave the line out if they prefer. Never carry a name over from the example.

## The value graph

Advisers look at the line first, so every paper has one. If the fund company publishes its daily or monthly values, save them as `[["YYYY-MM-DD", value], ...]` and run `scripts/chart.py series.json START END out.svg`. It draws a plain ten-year line (start = 100) and prints the largest fall from top to bottom. Before using it, check that the series gives the same period returns as the report. State the largest fall in the paper and say it is worked out from the company's own values. Add the index line only when its values come from a source you can name. If there is no series, say so under "Saknas" and show the yearly table alone.

## Photos and logos

Manager photos come from the fund company's own staff pages. Link or embed them for a private working paper only, and credit the source in the paper. Do not publish or pass on a paper with their photos without the fund company's permission. If no photo exists, show initials.

The fund company's logo sits top left on page 1, about 8 mm high, taken from its own website. The same private-use limit applies. If no clean logo is found, write the company name there instead.

The bundled example (`examples/exempel-fondgenomgang.pdf` and `assets/template.html`) uses a real fund's public figures but has no logo and no photos, and says it is not made by or with the fund company. Keep it that way in anything shared publicly: facts and figures can be quoted with their source, logos and staff photos need the owner's permission, and the raw daily price file is not bundled.

Build the PDF at A4 and tell the reader to print the PDF at 100 percent, not the web page.

## Limits

- Public data only. Never put client names, holdings or sums into a fund paper.
- The paper is a working document for a licensed adviser, not advice to an end client. Say so in the footer.
- Past returns say nothing certain about future returns. The footer says that too.

## Hand-back

One line with the bottom line, then the files (HTML and PDF), then two short lists: figures not found, and anything taken from a secondary source.
