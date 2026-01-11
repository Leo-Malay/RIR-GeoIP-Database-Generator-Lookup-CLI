# RIR GeoIP Database Generator & Lookup CLI

This project is a **CLI-based tool** that parses **RIR (Regional Internet Registry) delegated statistics files** and generates a local **GeoIP-style database** for IP address lookups.

RIR files are published by the five Regional Internet Registries and contain `|`-delimited records describing the **allocation of IPv4, IPv6, and ASN resources**. While these files do _not_ provide precise geolocation, they allow you to determine **where an IP address was allocated** and which **registry and country** it belongs to.

This project demonstrates how to:

- Fetch the latest RIR files
- Parse IPv4 and IPv6 allocation data
- Store normalized ranges in a SQLite database
- Perform IP lookups using a simple CLI
- Generate random test queries to validate database integrity

> ⚠️ **Important**: Allocation country ≠ physical location.  
> This tool provides _allocation-based_ GeoIP, not real-time user location.

![GeoIP DB generation and searching example](demo.png)

## Features

- Fetches latest RIR delegated statistics files
- Parses IPv4 and IPv6 allocations
- Generates a local SQLite database
- Fast IP → country / registry lookup
- CLI-based workflow
- Randomized test queries for validation
- Fully offline after database generation

## Usage

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Generate the GeoIP database

```bash
python3 cli.py --db geoip.db --urls urls.txt
```

- `--db` specifies the output SQLite database
- `--urls` contains the live RIR file URLs

This command:

- Downloads the latest RIR files
- Parses IPv4 and IPv6 entries
- Builds a normalized lookup table
- Generates random test cases to validate correctness

### Lookup an IP address

```bash
python3 cli.py --db geoip.db --search <IP_ADDRESS>
```

Example:

```bash
python3 cli.py --db geoip.db --search 8.8.8.8
```

## Data Source & Format Reference

RIR delegated statistics format is defined here:

[https://www.apnic.net/about-apnic/corporate-documents/documents/resource-guidelines/rir-statistics-exchange-format/](https://www.apnic.net/about-apnic/corporate-documents/documents/resource-guidelines/rir-statistics-exchange-format/)

The tool currently uses IPv4 and IPv6 allocation records. ASN records are parsed separately and may be used for future enhancements.

## Limitations

IP allocation country does not guarantee user location. Mobile networks, VPNs, CDNs, and cloud providers can distort results. No city-level or precise geolocation. Accuracy depends entirely on RIR allocation data

This project is intended for:

- Learning purposes
- Network analysis
- Research
- Logging / enrichment
- Educational tooling

## Project Status

This is a demo / experimental project showcasing how RIR data can be transformed into a usable lookup pipeline. It is not a replacement for commercial GeoIP databases.

## Future Improvements (Ideas)

- ASN-based country overrides
- BGP-derived IP → ASN enrichment
- Confidence scoring
- Bulk lookup support
- REST API wrapper
