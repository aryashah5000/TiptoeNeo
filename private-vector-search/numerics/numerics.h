#pragma once

#include <cstdint>
#include <cmath>
#include <limits>
#include <stdexcept>
#include <span>
#include <type_traits>
#include <vector>

namespace numerics {

struct Bounds {
    uint64_t score;
    uint64_t difference;
};

template<class Word, class Coordinate, int Fraction>
class Configuration {
public:
    static constexpr int ring = std::numeric_limits<Word>::digits;
    static constexpr int scale = 1 << Fraction;
    static_assert((std::is_same_v<Word, uint64_t> && std::is_same_v<Coordinate, int32_t> && Fraction == 16) ||
                  (std::is_same_v<Word, uint32_t> && std::is_same_v<Coordinate, int16_t> && Fraction == 14));

    // The caller supplies normalized coordinates. Do not depend on the current
    // floating-point rounding mode for tie handling.
    static Coordinate encode(double value) {
        if (!std::isfinite(value) || std::abs(value) > 1)
            throw std::invalid_argument("invalid normalized coordinate");
        const double scaled = std::abs(value) * scale;
        const int low = static_cast<int>(scaled);
        const double fraction = scaled - low;
        const int rounded = low + (fraction > 0.5 || (fraction == 0.5 && low % 2));
        return static_cast<Coordinate>(value < 0 ? -rounded : rounded);
    }

    static uint32_t decode_id(Word residue) {
        if (residue > std::numeric_limits<uint32_t>::max())
            throw std::invalid_argument("ID exceeds uint32");
        return static_cast<uint32_t>(residue);
    }

    static Bounds bounds(int dimension, int runtime_ring, int input_bits, int difference_bits) {
        if (dimension != 128 && dimension != 384)
            throw std::invalid_argument("unverified dimension");
        if (runtime_ring != ring || input_bits < 2 || difference_bits < 2 ||
            input_bits > ring - 1 || difference_bits > ring)
            throw std::invalid_argument("invalid ring or comparison widths");

        // Triangle inequality after rounding, then Cauchy-Schwarz.
        const uint64_t radius = scale + (dimension == 128 ? 6 : 10);
        const uint64_t score = radius * radius;
        if (score >= (uint64_t{1} << (input_bits - 1)) ||
            2 * score >= (uint64_t{1} << (difference_bits - 1)))
            throw std::invalid_argument("comparison may overflow");
        return {score, 2 * score};
    }

    Configuration(int dimension, int runtime_ring, int input_bits, int difference_bits)
        : dimension_(dimension), limit_(bounds(dimension, runtime_ring, input_bits, difference_bits)) {}

    // Isolated plaintext check only. Validate both inputs before any score products.
    Word score(std::span<const double> query, std::span<const double> item,
               bool valid = true) const {
        const auto x = checked(query, true);
        const auto y = checked(item, valid);
        Word sum = 0;
        for (int i = 0; i < dimension_; ++i)
            sum += Word(x[i]) * Word(y[i]);
        return sum;
    }

private:
    int dimension_;
    Bounds limit_;

    std::vector<Coordinate> checked(std::span<const double> row, bool valid) const {
        if (row.size() != static_cast<size_t>(dimension_))
            throw std::invalid_argument("dimension mismatch");
        uint64_t squared = 0;
        double norm = 0;
        std::vector<Coordinate> result;
        for (double value : row) {
            if (!valid && value != 0)
                throw std::invalid_argument("nonzero padding");
            const auto code = encode(value);
            squared += static_cast<int64_t>(code) * code;
            norm += value * value;
            result.push_back(code);
        }
        // Tolerate float32 normalization error. The integer bound is authoritative.
        if (squared > limit_.score || (valid && std::abs(norm - 1) > 1e-6))
            throw std::invalid_argument("invalid vector norm");
        return result;
    }
};

using A = Configuration<uint64_t, int32_t, 16>;
using B = Configuration<uint32_t, int16_t, 14>;

}  // namespace numerics
