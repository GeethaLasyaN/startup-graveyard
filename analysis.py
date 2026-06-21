def view_all(startups):

    print("\nFAILED STARTUPS DATABASE")
    print("=" * 50)

    for startup in startups:

        print(f"""
Startup Name  : {startup['name']}
Industry      : {startup['industry']}
Funding       : ${startup['funding']}M
Years Active  : {startup['years_active']}
Failure Cause : {startup['failure_reason']}
        """)

        print("-" * 50)


def search_startup(startups):

    name = input("\nEnter Startup Name: ")

    found = False

    for startup in startups:

        if startup["name"].lower() == name.lower():

            print(f"""
Startup Name  : {startup['name']}
Industry      : {startup['industry']}
Funding       : ${startup['funding']}M
Years Active  : {startup['years_active']}
Failure Cause : {startup['failure_reason']}
            """)

            found = True

    if not found:
        print("\nStartup not found.")


def industry_analysis(startups):

    industries = {}

    for startup in startups:

        industry = startup["industry"]

        if industry in industries:
            industries[industry] += 1
        else:
            industries[industry] = 1

    print("\nINDUSTRY ANALYSIS")
    print("=" * 30)

    for industry, count in industries.items():
        print(f"{industry}: {count}")


def failure_analysis(startups):

    failures = {}

    for startup in startups:

        reason = startup["failure_reason"]

        if reason in failures:
            failures[reason] += 1
        else:
            failures[reason] = 1

    print("\nFAILURE ANALYSIS")
    print("=" * 30)

    for reason, count in failures.items():
        print(f"{reason}: {count}")