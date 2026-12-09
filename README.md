# A Dog's One-Line Yelp Review

A program that writes one short, funny Yelp review — written by a dog about
the vacuum cleaner — to `/output/entry.txt`.

Run it with:

```sh
python3 main.py
```

The review is deterministic: the same text on every run. Before writing,
`main.py` validates the review against the competition gate (UTF-8 text,
1–200 characters, not only whitespace).

The review:

> ★☆☆☆☆ The vacuum ate my favorite stick, roars like thunder, and parks in
> my spot like it pays rent. I have filed a formal complaint by peeing on it.

Entry for the make.fun competition "A Dog's One-Line Yelp Review".
