#include "numerics.h"
#include <cassert>
#include <charconv>
#include <string_view>

#ifdef NDEBUG
#error "Assertions required for numerical checks"
#endif
#include <iostream>
#include <vector>
#include <random>

using namespace numerics;

template<class F>
void rejects(F call) {
    try {
        call();
        assert(false && "unsafe configuration or input accepted");
    } catch (const std::invalid_argument&) {}
}

template<class Config>
void encoding() {
    const int scale = Config::scale;
    for (int sign : {-1, 1}) {
        assert(Config::encode(sign) == sign * scale);
        for (int i = 0; i < scale; ++i) {
            const double half = sign * (i + 0.5) / scale;
            assert(Config::encode(half) == sign * (i + i % 2));
        }
    }
    rejects([] { Config::encode(1.01); });
    rejects([] { Config::encode(std::numeric_limits<double>::infinity()); });
    rejects([] { Config::encode(std::numeric_limits<double>::quiet_NaN()); });
}

template<class Config, class Word>
void oracle(int dimension, int width, int input, int difference) {
    Config config(dimension, width, input, difference);
    auto limits = Config::bounds(dimension, width, input, difference);
    std::cout << "d=" << dimension << " score=" << limits.score
              << " difference=" << limits.difference << '\n';
    std::vector<double> x(dimension), y(dimension);
    x[0] = 1;
    y[0] = -1;
    const int64_t unit = int64_t{Config::scale} * Config::scale;
    assert(config.score(x, x) == Word(unit));
    assert(config.score(x, y) == Word(-unit));
    assert(config.score(x, x) - config.score(x, y) == Word(2 * unit));
    y[0] = 0;
    assert(config.score(x, y, false) == 0);
    y[0] = std::numeric_limits<double>::min();
    rejects([&] { config.score(x, y, false); });
    y[0] = 0;
    rejects([&] { config.score(x, y); });
    rejects([&] { config.score(x, x, false); });
    y[1] = 1;
    assert(config.score(x, y) == 0);
    y[0] = 1;
    rejects([&] { config.score(x, y); });
    rejects([&] { config.score(x, {}); });
    for (uint32_t id : {0U, 1U, 0x7fffffffU, 0x80000000U, 0xffffffffU})
        assert(Config::decode_id(Word(id)) == id);
    if constexpr (sizeof(Word) > 4)
        rejects([] { Config::decode_id(Word{1} << 32); });

    std::mt19937 generator(16);
    for (int trial = 0; trial < 128; ++trial) {
        for (auto* vector : {&x, &y}) {
            double norm2 = 0;
            for (auto& value : *vector) {
                value = static_cast<int>(generator() % 2001) - 1000;
                norm2 += value * value;
            }
            for (auto& value : *vector)
                value /= std::sqrt(norm2);
        }
        // Independent signed, exact accumulation with library rounding.
        int64_t expected = 0;
        for (int i = 0; i < dimension; ++i)
            expected += std::llrint(x[i] * Config::scale) * std::llrint(y[i] * Config::scale);
        assert(config.score(x, y) == Word(expected));
    }
}

int bits(std::string_view arg) {
    int result;
    const auto end = arg.data() + arg.size();
    const auto parsed = std::from_chars(arg.data(), end, result);
    if (parsed.ec != std::errc() || parsed.ptr != end)
        throw std::invalid_argument("expected integer width");
    return result;
}

int main(int argc, char** argv) try {
    if (argc != 4)
        throw std::invalid_argument("expected ring, input and difference widths");
    const int width = bits(argv[1]), input = bits(argv[2]), difference = bits(argv[3]);
    if (width == 64) {
        encoding<A>();
        for (int d : {128, 384})
            oracle<A, uint64_t>(d, width, input, difference);
    } else if (width == 32) {
        encoding<B>();
        for (int d : {128, 384})
            oracle<B, uint32_t>(d, width, input, difference);
    } else {
        throw std::invalid_argument("unsupported runtime ring");
    }
    rejects([] { B::bounds(384, 32, 29, 32); });
    rejects([] { B::bounds(384, 32, 31, 30); });
    rejects([] { B::bounds(384, 64, 63, 64); });
    rejects([] { A::bounds(129, 64, 63, 64); });
} catch (const std::invalid_argument& e) {
    std::cerr << e.what() << '\n';
    return 2;
}
