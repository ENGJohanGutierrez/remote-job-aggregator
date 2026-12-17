# Remote job aggregator

A Python script that collects remote job posts from the RemoteOK and Remotive APIs, puts them in one format, scores them and saves the ranked list to a CSV file. I built it to find entry level data and software roles faster.

## How it works

1. `extractors` downloads the posts from each API.
2. `parsers` maps both responses to the same fields.
3. `scoring` adds points for keywords in the title and tags, favors junior roles and lowers senior ones.
4. `storage` writes the result to `data/jobs.csv`.

## Run

```
pip install -r requirements.txt
python scraper/main.py
```

To change the search, edit the `keywords` list in `scraper/main.py`.

## Tests

```
pip install pytest
pytest
```

Job data comes from [Remote OK](https://remoteok.com) and [Remotive](https://remotive.com).
