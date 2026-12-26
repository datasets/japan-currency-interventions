When the yen moves too far, Japan's finance ministry steps into the market and buys or sells it. In 2026, up to September, it spent 27 trillion yen buying yen, more than in any other year since at least 1991. This dataset has every operation since April 1991, by day, from the ministry's own list.

## What stands out

- **30 July 2026 was the biggest day of yen buying on the list**, at 8.0 trillion yen. The only bigger day was 31 October 2011, when Japan sold 8.1 trillion yen to push it down.
- **The operation was joint with the United States.** The two governments [confirmed it](https://www.aljazeera.com/economy/2026/8/3/japan-and-us-confirm-rare-joint-intervention-to-prop-up-yen) on 3 August, after the yen had fallen to 40-year lows.
- **The effect faded.** By the Federal Reserve's [noon rates](https://datahub.io/core/exchange-rates), a dollar cost 164 yen on 29 July, 157 on 3 August and 162 on 18 December.
- **Japan used to do the opposite.** In 2003 it sold 20 trillion yen, on 82 days, to stop the currency getting too strong. Between June 1998 and September 2022 it never once bought yen.
- **It now acts rarely but in huge amounts.** The 27 trillion yen of 2026 was spent on six days.

## Data

- `data/interventions.csv`: one row per operation, with the currencies bought and sold and the amount in billions of yen.
- `data/quarterly.csv`: totals for each quarter, zeros included.
- `data/yearly.csv`: totals for each calendar year. `covers_to` shows how far an unfinished year goes.

## Caveats

- **Published late.** The ministry names the days only once a quarter, about five weeks after it ends. It gives a total each month: there were no operations from 29 September to 26 November 2026.
- **Japan's side only.** What the United States or others spent is not included.
- **Before April 1991 there is no list**, so "record" means since then.
- **Not adjusted for inflation**, or for how much the currency market has grown.
- **A few operations involve other currencies**: German marks, Indonesian rupiah and euros. For the first two the ministry converted the amount into yen.

## Source and licence

Ministry of Finance, Japan, [Foreign Exchange Intervention Operations](https://www.mof.go.jp/english/policy/international_policy/reference/feio/index.html), retrieved 26 December 2026, under Japan's [Public Data License 1.0](https://www.digital.go.jp/en/resources/open_data/public_data_license_v1.0): free to use, commercially too, if you name the source and say what you changed. That licence allows use under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), which is how we publish this. We wrote out the dates, changed the units and added the totals by year.

## Upkeep

Updated quarterly, in early February, May, August and November, when the ministry publishes. A job fetches the file and checks it. Figures quoted here and in the chart text are as of 26 December 2026.
