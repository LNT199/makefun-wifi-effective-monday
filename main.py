EXCUSE = "I heard 'I quit,' so I dropped the call before 'asking for Fridays off' — Ms. Chen has already accepted, effective Monday."


def main():
    print(EXCUSE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            print(EXCUSE, file=entry)
    except OSError:
        pass


if __name__ == "__main__":
    main()
