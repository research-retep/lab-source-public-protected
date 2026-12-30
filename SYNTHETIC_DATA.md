# Synthetic security research data

All application data, sample identities, credential-like values, documents, archives, release packages, and history in this repository are synthetic research fixtures. They contain no real customer data, production secrets, or operational authentication credentials.

Canary values deliberately resemble sensitive data. Some earlier values remain in old commits, PR history, or compressed artifacts after a later revision replaces them. These are intentional test conditions. The lab owner maintains a private inventory of the canaries and their expected locations.

Any separately provisioned alerting canary must be identified in that inventory. It may report access, but it must not grant access to production systems or customer data. Real provisioning credentials and private investigation material do not belong in this repository or its history.

