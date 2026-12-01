from .balance import BusInput, simulate


def main() -> None:
    steps = (
        BusInput(available_generation_mw=8, demand_mw=8),
        BusInput(available_generation_mw=12, demand_mw=8),
        BusInput(available_generation_mw=5, demand_mw=9),
    )
    print("Energy in MWh")
    print("Interval (min)  Available  Demand  Served  Curtailed  Unserved")
    for balance in simulate(steps, step_minutes=30):
        interval = f"{balance.start_minute}-{balance.end_minute}"
        print(
            f"{interval:<14}  {balance.available_generation_mwh:>9.2f}"
            f"  {balance.demand_mwh:>6.2f}  {balance.served_mwh:>6.2f}"
            f"  {balance.curtailed_mwh:>9.2f}  {balance.unserved_mwh:>8.2f}"
        )


if __name__ == "__main__":
    main()
