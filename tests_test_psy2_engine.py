import math
from decimal import Decimal, ROUND_HALF_UP

def money(val):
    return Decimal(str(val)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

def run_psy2_tests():
    # 1. Baseline capacity & cost checks
    staff_hours, hours_per_unit, program_seats = 25.0, 0.5, 50
    capacity = min(math.floor(staff_hours / hours_per_unit), program_seats)
    assert capacity == 50, f"Expected capacity 50, got {capacity}"

    v_unit = Decimal("3.00") + Decimal("2.00") + Decimal("1.00")
    f_cost = Decimal("200.00") + Decimal("100.00") + Decimal("150.00") + Decimal("100.00")
    assert v_unit == Decimal("6.00")
    assert f_cost == Decimal("550.00")

    # 2. Zero sales check
    assert Decimal("0") * Decimal("30") - (Decimal("0") * v_unit + f_cost) == Decimal("-550.00")

    # 3. 3-Month Fixture Replay
    cash = Decimal("3000.00")
    fixtures = [
        ("2027-01", 70, 50, Decimal("0.00"), 50, Decimal("1500.00"), Decimal("850.00"), Decimal("650.00"), Decimal("3650.00")),
        ("2027-02", 77, 50, Decimal("100.00"), 50, Decimal("1500.00"), Decimal("950.00"), Decimal("550.00"), Decimal("4200.00")),
        ("2027-03", 63, 37, Decimal("0.00"), 37, Decimal("1110.00"), Decimal("772.00"), Decimal("338.00"), Decimal("4538.00")),
    ]
    for m, req, cap_ov, ad, exp_sold, exp_rev, exp_tot, exp_prof, exp_cash in fixtures:
        sold = min(req, cap_ov)
        rev = Decimal("30.00") * Decimal(sold)
        tot_exp = v_unit * Decimal(sold) + f_cost + ad
        prof = rev - tot_exp
        cash += prof
        assert sold == exp_sold
        assert rev == exp_rev
        assert tot_exp == exp_tot
        assert prof == exp_prof
        assert cash == exp_cash

    # 4. Business-specific quality separation test (completion_rate = 0.50)
    sold = 50
    completed = math.floor(sold * 0.50)
    rev = Decimal("30.00") * Decimal(sold)
    prof = rev - (v_unit * Decimal(sold) + f_cost)
    assert completed == 25
    assert rev == Decimal("1500.00")
    assert prof == Decimal("650.00")

    # 5. Precalculus PSY-2 math checks
    assert round(550.0 / 50.0 + 6.0, 2) == 17.00  # A(50) = $17.00/seat
    d_month4 = 70 * (1 + 0.20 * math.sin(2 * math.pi * (4 - 1) / 12))
    d_month10 = 70 * (1 + 0.20 * math.sin(2 * math.pi * (10 - 1) / 12))
    assert round(d_month4, 2) == 84.00
    assert round(d_month10, 2) == 56.00

    print("ALL PSY-2 ACCEPTANCE TESTS PASSED!")

if __name__ == "__main__":
    run_psy2_tests()