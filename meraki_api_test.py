#!/usr/bin/env python3
import os
import sys

import meraki


def main():
    api_key = os.getenv("MERAKI_API_KEY")
    if not api_key:
        print("Missing MERAKI_API_KEY environment variable.")
        return 1

    dashboard = meraki.DashboardAPI(api_key=api_key, print_console=False, suppress_logging=True)
    organizations = dashboard.organizations.getOrganizations()

    if not organizations:
        print("No organizations available for this API key.")
        return 0

    org_id = organizations[0]["id"]
    print(org_id)
    print(dashboard.organizations.getOrganizationPolicyObjects(org_id))
    return 0


if __name__ == "__main__":
    sys.exit(main())
