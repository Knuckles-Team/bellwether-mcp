"""What Bellwether provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Read crypto market rankings and quotes, US Federal Reserve economic series "
        "as they were known on any past date, and the Fed's rate-decision calendar."
    ),
    asks=(
        "What are the ten largest cryptocurrencies by market cap right now?",
        "What did the Fed funds rate series look like as published on 2022-06-01?",
        "List the last few FOMC decisions with the target range and whether they hiked, cut or held.",
    ),
    example=ProfileExample(
        tool="fomc_calendar_list",
        arguments={},
        text="Returns the recent Federal Reserve rate decisions with date, outcome and target range; needs no key and changes nothing.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Crypto market data",
            can_do="Get market-cap rankings, quotes for chosen symbols and total market figures such as dominance and 24 hour volume.",
            tools=("cmc_*",),
        ),
        ProfilePurpose(
            purpose="Economic series",
            can_do="Read Federal Reserve economic series, see every date a series was revised, and read it exactly as published on a past date.",
            tools=("fred_*",),
        ),
        ProfilePurpose(
            purpose="Fed decision calendar",
            can_do="List Federal Open Market Committee decisions with date, outcome, target range and source link.",
            tools=("fomc_calendar_list",),
        ),
        ProfilePurpose(
            purpose="Licensed ETF flow data",
            can_do="Read a bounded snapshot of licensed Bitcoin ETF flow and sentiment data, when the operator supplies the licence tag and a key.",
            tools=("coinglass_macro_snapshot",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="BELLWETHER_CMC_API_KEY",
            required=False,
            meaning="Your CoinMarketCap key; needed for the crypto market tools.",
            example="your-cmc-key",
        ),
        ProfileSetting(
            name="BELLWETHER_FRED_API_KEY",
            required=False,
            meaning="Your FRED key; needed for the economic series tools.",
            example="your-fred-key",
        ),
        ProfileSetting(
            name="CONTACT_EMAIL",
            required=False,
            meaning="Contact address sent in the User-Agent of requests to public data sources.",
            example="you@example.com",
        ),
        ProfileSetting(
            name="USER_AGENT",
            required=False,
            meaning="Override the User-Agent sent to data sources.",
        ),
        ProfileSetting(
            name="CMC_BASE_URL",
            required=False,
            meaning="Override the crypto market data endpoint.",
        ),
        ProfileSetting(
            name="FRED_BASE_URL",
            required=False,
            meaning="Override the economic series endpoint.",
        ),
        ProfileSetting(
            name="FOMC_SOURCE_URL",
            required=False,
            meaning="Override the source of the rate-decision calendar.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Bellwether",
    profile=PROFILE,
)
