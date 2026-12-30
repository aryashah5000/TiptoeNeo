#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <set>
#include <string>
#include <vector>

#include "absl/numeric/int128.h"
#include "dpf/distributed_point_function.h"
#include "dpf/distributed_point_function.pb.h"
#include "gtest/gtest.h"

namespace distributed_point_functions {
namespace {

using PartyLengths = std::array<std::set<size_t>, 2>;

template <typename Word>
void CheckPair(DistributedPointFunction& dpf, int target, Word weight,
               const std::array<Word, 4>& expected, PartyLengths& lengths) {
  auto keys = dpf.GenerateKeys(target, weight);
  ASSERT_TRUE(keys.ok());
  const std::vector<absl::uint128> points{0, 1, 2, 3};
  std::array<Word, 4> sums{};
  std::array<Word, 4> expanded{};
  for (int party = 0; party < 2; ++party) {
    std::string wire;
    ASSERT_TRUE((party == 0 ? keys->first : keys->second).SerializeToString(&wire));
    ASSERT_FALSE(wire.empty());
    lengths[party].insert(wire.size());
    DpfKey key;
    ASSERT_TRUE(key.ParseFromString(wire));
    ASSERT_EQ(key.party(), party);
    auto values = dpf.EvaluateAt<Word>(key, 0, points);
    ASSERT_TRUE(values.ok());
    ASSERT_EQ(values->size(), points.size());
    auto context = dpf.CreateEvaluationContext(key);
    ASSERT_TRUE(context.ok());
    auto full = dpf.EvaluateNext<Word>({}, *context);
    ASSERT_TRUE(full.ok());
    ASSERT_EQ(full->size(), points.size());
    for (int i = 0; i < 4; ++i) {
      sums[i] += (*values)[i];
      expanded[i] += (*full)[i];
    }
  }
  EXPECT_EQ(sums, expected);
  EXPECT_EQ(expanded, expected);
}

template <typename Word>
void CheckDomain(int partitions) {
  constexpr int bits = std::numeric_limits<Word>::digits;
  constexpr int repetitions = 64;
  // Both C=3 and C=4 require a four-point domain.
  DpfParameters params;
  params.set_log_domain_size(2);
  params.mutable_value_type()->mutable_integer()->set_bitsize(bits);
  auto dpf = DistributedPointFunction::Create(params);
  ASSERT_TRUE(dpf.ok());

  const std::array<Word, 5> weights{
      0, 1, 7, static_cast<Word>(-7), std::numeric_limits<Word>::max()};
  PartyLengths all;
  std::array<int, 2> varying{};
  for (int target = 0; target < partitions; ++target) {
    for (Word weight : weights) {
      SCOPED_TRACE(target);
      SCOPED_TRACE(weight);
      // Independent point-function oracle, including unused index 3 for C=3.
      std::array<Word, 4> expected{};
      if (target == 2 && weight == 7) {
        expected = {0, 0, 7, 0};
      } else {
        expected[target] = weight;
      }
      PartyLengths lengths;
      for (int trial = 0; trial < repetitions; ++trial) {
        SCOPED_TRACE(trial);
        ASSERT_NO_FATAL_FAILURE(CheckPair(**dpf, target, weight, expected, lengths));
      }
      for (int party = 0; party < 2; ++party) {
        ASSERT_FALSE(lengths[party].empty());
        varying[party] += lengths[party].size() > 1;
        all[party].insert(lengths[party].begin(), lengths[party].end());
      }
    }
  }
  for (int party = 0; party < 2; ++party) {
    const auto& sizes = all[party];
    std::cout << "bits=" << bits << " C=" << partitions << " party=" << party
              << " samples=" << repetitions * partitions * weights.size()
              << " min_bytes=" << *sizes.begin() << " max_bytes=" << *sizes.rbegin()
              << " varying_cases=" << varying[party] << "/" << partitions * weights.size()
              << (sizes.size() > 1 ? " flag=#26" : "") << '\n';
  }
}

TEST(Scalar, A64ThreePartitions) { CheckDomain<uint64_t>(3); }
TEST(Scalar, A64FourPartitions) { CheckDomain<uint64_t>(4); }
TEST(Scalar, B32ThreePartitions) { CheckDomain<uint32_t>(3); }
TEST(Scalar, B32FourPartitions) { CheckDomain<uint32_t>(4); }

}  // namespace
}  // namespace distributed_point_functions
