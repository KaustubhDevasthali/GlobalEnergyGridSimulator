import unittest

from global_energy_grid_simulator import BusBalance, BusInput, VirtualClock, simulate


class VirtualClockTests(unittest.TestCase):
    def test_advance_returns_next_tick_without_changing_original(self):
        initial = VirtualClock(step_minutes=15)
        first = initial.advance()
        second = first.advance()

        self.assertEqual((initial.tick, first.tick, second.tick), (0, 1, 2))
        self.assertEqual(
            (initial.elapsed_minutes, first.elapsed_minutes, second.elapsed_minutes),
            (0, 15, 30),
        )
        self.assertEqual(first, initial.advance())

    def test_invalid_clock_values(self):
        for step_minutes in (0, -1, 0.5, True):
            with self.subTest(step_minutes=step_minutes), self.assertRaises(ValueError):
                VirtualClock(step_minutes=step_minutes)
        for tick in (-1, 1.5, True):
            with self.subTest(tick=tick), self.assertRaises(ValueError):
                VirtualClock(step_minutes=15, tick=tick)


class BusBalanceTests(unittest.TestCase):
    def test_balanced_surplus_and_shortage_intervals(self):
        steps = (BusInput(8, 8), BusInput(12, 8), BusInput(5, 9))

        self.assertEqual(
            list(simulate(steps, step_minutes=30)),
            [
                BusBalance(0, 30, 4.0, 4.0, 4.0, 0.0, 0.0),
                BusBalance(30, 60, 6.0, 4.0, 4.0, 2.0, 0.0),
                BusBalance(60, 90, 2.5, 4.5, 2.5, 0.0, 2.0),
            ],
        )

    def test_conserves_available_and_requested_energy(self):
        steps = (BusInput(10.1, 1.2), BusInput(1.2, 10.1), BusInput(0.0, 0.0))
        for balance in simulate(steps, step_minutes=7):
            with self.subTest(start_minute=balance.start_minute):
                self.assertAlmostEqual(
                    balance.available_generation_mwh,
                    balance.served_mwh + balance.curtailed_mwh,
                )
                self.assertAlmostEqual(
                    balance.demand_mwh,
                    balance.served_mwh + balance.unserved_mwh,
                )
                self.assertGreaterEqual(balance.served_mwh, 0)
                self.assertGreaterEqual(balance.curtailed_mwh, 0)
                self.assertGreaterEqual(balance.unserved_mwh, 0)
                self.assertEqual(min(balance.curtailed_mwh, balance.unserved_mwh), 0)

    def test_repeated_runs_produce_identical_results(self):
        steps = (BusInput(0, 3.7), BusInput(5.3, 0))
        self.assertEqual(
            list(simulate(iter(steps), step_minutes=17)),
            list(simulate(iter(steps), step_minutes=17)),
        )

    def test_empty_scenario(self):
        self.assertEqual(list(simulate([], step_minutes=30)), [])

    def test_invalid_power_inputs(self):
        for power_mw in (-1, float("inf"), float("-inf"), float("nan")):
            with self.subTest(power_mw=power_mw):
                with self.assertRaises(ValueError):
                    BusInput(power_mw, 0)
                with self.assertRaises(ValueError):
                    BusInput(0, power_mw)

    def test_rejects_nonfinite_interval_energy(self):
        with self.assertRaisesRegex(ValueError, "interval energy must be finite"):
            list(simulate([BusInput(1e308, 0)], step_minutes=120))
