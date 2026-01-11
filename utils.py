import ipaddress
import pycountry

def ip_to_int(ip):
    return int(ipaddress.ip_address(ip))

def pad_ip(ip_int):
    return str(ip_int).zfill(39)

def rir_region_name(region):
    return {
        "ARIN": "North America & parts of the Caribbean",
        "RIPE": "Europe, Middle East, Central Asia",
        "RIPENCC": "Europe, Middle East, Central Asia",
        "APNIC": "Asia-Pacific",
        "LACNIC": "Latin America & Caribbean",
        "AFRINIC": "Africa"
    }[region]

def get_country_name(alpha2_code):
    try:
        country = pycountry.countries.get(alpha_2=alpha2_code.upper())
        if country:
            return country.name
        else:
            return "Country code not found"
    except AttributeError:
        return "Invalid input format"