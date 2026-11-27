import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, factorial


def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
        return
    for count in range(total + 1):
        yield from compositions(total - count, length - 1, prefix + (count,))


def variation(counts):
    return sum(abs(counts[(index + 1) % len(counts)] - count)
               for index, count in enumerate(counts))


def weighted_histogram(bins, draws):
    histogram = Counter()
    vectors = 0
    for counts in compositions(draws, bins):
        denominator = 1
        for count in counts:
            denominator *= factorial(count)
        quotient, remainder = divmod(factorial(draws), denominator)
        assert remainder == 0
        histogram[variation(counts)] += quotient
        vectors += 1
    assert vectors == comb(draws + bins - 1, bins - 1)
    assert sum(histogram.values()) == bins ** draws
    return histogram


def history_histogram(bins, draws):
    histogram = Counter()
    for history in product(range(bins), repeat=draws):
        counts = [0] * bins
        for label in history:
            counts[label] += 1
        histogram[variation(counts)] += 1
    return histogram


def moments(histogram):
    return [sum(weight * value ** power for value, weight in histogram.items())
            for power in range(3)]


def normalized_variance(histogram, draws):
    total, first, second = moments(histogram)
    return (Fraction(second, total) - Fraction(first, total) ** 2) / draws


def polynomial_add(left, right):
    result = [0] * max(len(left), len(right))
    for index, coefficient in enumerate(left):
        result[index] += coefficient
    for index, coefficient in enumerate(right):
        result[index] += coefficient
    return result


def polynomial_multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for left_index, left_coefficient in enumerate(left):
        for right_index, right_coefficient in enumerate(right):
            result[left_index + right_index] += left_coefficient * right_coefficient
    return result


def polynomial_scale(polynomial, scalar):
    return [coefficient * scalar for coefficient in polynomial]


def pattern_histogram(bins):
    assert bins >= 5
    histogram = Counter()
    histogram[8] += bins
    histogram[6] += 8 * bins
    histogram[8] += 4 * bins * (bins - 3)
    histogram[4] += 6 * bins
    histogram[8] += 3 * bins * (bins - 3)
    histogram[4] += 36 * bins
    histogram[6] += 36 * bins * (bins - 4)
    histogram[8] += 6 * bins * (bins - 4) * (bins - 5)
    for runs in range(1, 5):
        choices = 0 if bins - 4 < runs else Fraction(
            bins * comb(3, runs - 1) * comb(bins - 5, runs - 1), runs)
        assert int(choices) == choices
        histogram[2 * runs] += 24 * int(choices)
    return +histogram


def four_draw_variance(bins):
    return (Fraction(12, bins) - Fraction(96, bins ** 2) + Fraction(464, bins ** 3)
            - Fraction(1056, bins ** 4) + Fraction(960, bins ** 5) - Fraction(400, bins ** 6))


def low_draw_variance(bins, draws):
    if draws == 1:
        return Fraction(0)
    if draws == 2:
        return Fraction(4, bins) - Fraction(8, bins ** 2)
    assert draws == 3
    return (Fraction(8, bins) - Fraction(40, bins ** 2)
            + Fraction(96, bins ** 3) - Fraction(48, bins ** 4))


def local_moment_polynomial(draws, width, statistic):
    coefficients = [0] * (draws + 1)
    for counts in compositions(draws, width + 1):
        remaining = counts[-1]
        occupied_draws = draws - remaining
        weight = factorial(draws)
        denominator = 1
        for count in counts:
            denominator *= factorial(count)
        weight, remainder = divmod(weight, denominator)
        assert remainder == 0
        value = statistic(counts[:-1])
        for power in range(remaining + 1):
            coefficients[occupied_draws + power] += (
                weight * value * comb(remaining, power) * (-width) ** power)
    return coefficients


def fixed_sample_polynomial(draws):
    first = local_moment_polynomial(draws, 2, lambda counts: min(counts))
    second = local_moment_polynomial(draws, 2, lambda counts: min(counts) ** 2)
    adjacent = local_moment_polynomial(
        draws, 3, lambda counts: min(counts[0], counts[1]) * min(counts[1], counts[2]))
    disjoint = local_moment_polynomial(
        draws, 4, lambda counts: min(counts[0], counts[1]) * min(counts[2], counts[3]))
    first_squared = polynomial_multiply(first, first)
    assert first[:2] == second[:2] == [0, 0]
    assert all(value == 0 for value in adjacent[:3] + disjoint[:4])

    def coefficient(polynomial, power):
        return polynomial[power] if power < len(polynomial) else 0

    return [Fraction(4, draws) * (
        coefficient(second, power + 1) + 2 * coefficient(adjacent, power + 1)
        + coefficient(disjoint, power + 2) - 3 * coefficient(disjoint, power + 1)
        - coefficient(first_squared, power + 2)) for power in range(2 * draws - 1)]


def evaluate_polynomial(coefficients, argument):
    value = Fraction(0)
    for coefficient in reversed(coefficients):
        value = value * argument + coefficient
    return value


def profile_checks():
    for bins in range(3, 31):
        for draws in range(1, 4):
            histogram = weighted_histogram(bins, draws)
            assert normalized_variance(histogram, draws) == low_draw_variance(bins, draws)
            if bins <= 10:
                assert histogram == history_histogram(bins, draws)
        assert low_draw_variance(bins, 2) < low_draw_variance(bins, 3)
        assert low_draw_variance(bins, 3) > low_draw_variance(bins + 1, 3)
        if bins > 4:
            assert low_draw_variance(bins, 2) < low_draw_variance(bins - 1, 2)
    assert low_draw_variance(4, 2) - low_draw_variance(3, 2) == Fraction(1, 18)
    assert low_draw_variance(3, 3) - four_draw_variance(3) == Fraction(220, 729)
    assert polynomial_add(polynomial_multiply([0, 1], polynomial_multiply(
        [Fraction(-1, 2), 1], [Fraction(-1, 2), 1])), [21, Fraction(11, 4)]) == [21, 3, -1, 1]
    assert [sum(coefficient * comb(power, index) * 3 ** (power - index)
                for power, coefficient in enumerate([-12, 24, -8, 1]) if power >= index)
            for index in range(4)] == [15, 3, 1, 1]
    polynomials = {}
    for draws in range(2, 13):
        coefficients = fixed_sample_polynomial(draws)
        assert len(coefficients) <= 2 * draws - 1
        assert coefficients[:3] == [0, 4 * (draws - 1), -4 * (draws - 1) * (3 * draws - 4)]
        if draws <= 8:
            for bins in range(4, 9):
                assert evaluate_polynomial(coefficients, Fraction(1, bins)) == normalized_variance(
                    weighted_histogram(bins, draws), draws)
        polynomials[str(draws)] = [str(coefficient) for coefficient in coefficients]
    assert polynomials['2'] == ['0', '4', '-8']
    assert polynomials['3'] == ['0', '8', '-40', '96', '-48']
    assert polynomials['4'] == ['0', '12', '-96', '464', '-1056', '960', '-400']
    return {
        'low_draw_compositions': '1<=N<=3; 3<=n<=30',
        'low_draw_ordered_histories': '1<=N<=3; 3<=n<=10',
        'local_formula_compositions': '2<=N<=8; 4<=n<=8',
        'local_formula_coefficients': '2<=N<=12; first two coefficients and degree bound',
        'polynomials_in_inverse_bin_count': polynomials,
        'least_bin_failure': {'n': 3, 'N': 2, 'strict_gap': '1/18'},
        'least_sample_step_failure': {'n': 3, 'N': 3, 'strict_gap': '220/729'},
    }


def main():
    selected = {}
    for bins, draws, expected_moments, expected_variance in (
        (3, 4, [81, 312, 1488], Fraction(644, 729)),
        (4, 4, [256, 1120, 5888], Fraction(247, 256)),
        (4, 5, [1024, 5040, 29600], Fraction(3835, 4096)),
    ):
        histogram = weighted_histogram(bins, draws)
        assert histogram == history_histogram(bins, draws)
        assert moments(histogram) == expected_moments
        variance = normalized_variance(histogram, draws)
        assert variance == expected_variance
        selected[f"n={bins},N={draws}"] = {
            "weighted_distribution": dict(sorted(histogram.items())),
            "moments": expected_moments,
            "variance_per_draw": str(variance),
        }

    coefficient_histogram = {
        2: [0, 24],
        4: [0, -138, 36],
        6: [0, 224, -96, 12],
        8: [0, -110, 60, -12, 1],
    }
    moment_polynomials = []
    for power in range(3):
        polynomial = [0]
        for value, coefficients in coefficient_histogram.items():
            polynomial = polynomial_add(polynomial, polynomial_scale(coefficients, value ** power))
        moment_polynomials.append(polynomial)
    assert moment_polynomials == [[0, 0, 0, 0, 1], [0, -40, 48, -24, 8],
                                  [0, -1088, 960, -336, 64]]
    first = [8, -24, 48, -40]
    second = [64, -336, 960, -1088]
    variance = polynomial_scale(polynomial_add(
        second, polynomial_scale(polynomial_multiply(first, first), -1)), Fraction(1, 4))
    assert variance == [0, 12, -96, 464, -1056, 960, -400]

    derivative_numerator = [Fraction(power * variance[power], 12)
                            for power in range(6, 0, -1)]
    assert derivative_numerator == [-200, 400, -352, 116, -16, 1]
    shifted = [sum(coefficient * comb(power, index) * 4 ** (power - index)
                   for power, coefficient in enumerate(derivative_numerator) if power >= index)
               for index in range(6)]
    assert shifted == [120, 336, 144, 20, 4, 1]
    for bins in range(3, 19):
        histogram = weighted_histogram(bins, 4)
        assert moments(histogram) == [bins ** 4, 8 * bins ** 4 - 24 * bins ** 3 + 48 * bins ** 2 - 40 * bins,
                                      64 * bins ** 4 - 336 * bins ** 3 + 960 * bins ** 2 - 1088 * bins]
        assert normalized_variance(histogram, 4) == four_draw_variance(bins)
        if bins >= 5:
            assert histogram == pattern_histogram(bins)
            assert four_draw_variance(bins) < four_draw_variance(bins - 1)
        if bins <= 10:
            assert histogram == history_histogram(bins, 4)
    assert four_draw_variance(3) < four_draw_variance(4)
    assert four_draw_variance(4) - four_draw_variance(3) == Fraction(15199, 186624)
    assert four_draw_variance(4) - Fraction(3835, 4096) == Fraction(117, 4096)
    print(json.dumps({
        "selected_parameters": selected,
        "four_draw_formula": "12/n - 96/n^2 + 464/n^3 - 1056/n^4 + 960/n^5 - 400/n^6",
        "finite_composition_checks": "N=4, 3<=n<=18; additionally (n,N)=(4,5)",
        "independent_ordered_history_checks": "N=4, 3<=n<=10; additionally (n,N)=(4,5)",
        "symbolic_checks": "moment expansion, variance identity, positive-coefficient derivative shift",
        "fixed_sample_checks": profile_checks(),
        "status": "ALL_CHECKS_OK",
    }, indent=2))


if __name__ == "__main__":
    main()
