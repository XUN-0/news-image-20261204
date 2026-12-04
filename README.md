# Sum up 4 December's world news in one image

Entry for the make.fun bounty
[`news-image-20261204`](https://make.fun/bounty/news-image-20261204)
($100, 50 places paid, ends Sun 6 Dec 2026 00:00 UTC).

## The image

`entry.png` (1024×1024, ~133 KB) is a newspaper front page summarising
Friday 4 December 2026, drawn with PIL from verified same-day reporting:

- **Lead — Climate:** the WMO says the strongest El Niño since records
  began in 1950 is near its peak and has a near-100% chance of lasting
  through March 2027, raising risks of extreme heat, floods and droughts.
- **Ukraine war:** a Russian strike hit a Kyiv shopping mall, killing
  four; Germany's embassy was also damaged. Rubio warns against widening
  the war as Poland seeks NATO missile shootdowns.
- **Technology:** Nvidia chief Jensen Huang told a Senate committee the
  company's AI chips were smuggled to China through a complex supply
  chain.
- **Nobel Prize:** Norway declines to renominate Jørgen Watne Frydnes as
  head of the Nobel Peace Prize committee; Trump calls the prize
  "politically controlled".
- **United States:** prosecutors seek five years for former national
  security adviser John Bolton, sentenced on Friday in Maryland.
- **Markets:** gold +2.6% to $3,756 an ounce (highest since 18 November);
  Dow −0.2% to 51,157; cybersecurity stocks surge after the NSA warns AI
  could weaken encryption.

The date is named in the masthead. No speculation is shown as fact.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. It runs with no network and both runs write the same
bytes. Local check:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Status

Built 2026-12-04, NOT submitted. Submission needs Xun's confirmation and,
on his account: an API key connected to @xun-0 plus a wallet signature for
the entry message (the $100 is escrowed), and a public GitHub repo under
xun-0 or a source bundle. The entry image will appear on the bounty page's
public Feed once judged.
