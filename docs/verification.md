# Verification for ShardDeck Homoglyph 0.2.0

## Elasticsearch 9.6.0

The same stable API ZIP passed installation and behavior checks on Elasticsearch **9.0.0, 9.5.3 and 9.6.0**. Its filename ends in `9.0.0.zip` because that is the API baseline. The [engine report](../qa/integration/verification.json) identifies the exact ZIP by SHA-256 for each run.

Elasticsearch 9.6.0 also passed [coexistence checks](../qa/integration/coexistence.json) with Elastic’s optional `analysis-icu` plugin. The checks exercised both filters separately and in a chain. The stable API ignores unknown setting names, so run `python3 tools/validate_config.py` on your index configuration to catch misspellings.

## Functional checks on 2026-12-29

The Gradle build and additional Elasticsearch 7.17.29 package passed [94 tests across eleven suites](../qa/contracts/verification.json), with no failures, errors or skips. Coverage includes 5,000 seeded Unicode reference cases, expansion cardinality and ordering, multilingual fixtures, input and output limits, malformed input, original preservation, concurrent admission, abandonment, attribute mutation and source lifecycle failures.

The [integration suite](../qa/integration/verification.json) also passed on Elasticsearch **7.17.3, 7.17.29, 8.0.0, 8.7.0 and 8.19.21** and OpenSearch **2.19.6 and 3.8.0**. It covers filter registration, normalization, expansion, indexing and search, invalid settings, bulk item isolation, query rejection and recovery. Each of the ten nodes used a 512 MiB heap and a 2 GiB container limit. None ran out of memory.

Elasticsearch 7.17.3 also passed on [Java 11.0.33.1](../qa/integration/java11.json). The [bytecode audit](../qa/bytecode.json) verifies the Java release ceilings for all seven packages. A second build in a separate directory with the same toolchains and the Gradle build cache disabled reproduced all seven ZIPs byte for byte.

Both [Unicode profiles](design.md) still use ICU4J 78.1 and Unicode 17. The package audit checks the four runtime JARs, class namespaces, descriptor registration, Unicode resources, profile fingerprints, ICU checksum, embedded source, notices and SBOM metadata. The manifest associates engine results only with matching ZIP hashes. The [data generation report](../qa/data-generation.json) records the earlier reproduction of all 20,937 bounds entries.

## Smoke tests

The runtime JARs from the Elasticsearch 9 ZIP passed [120 seconds of memory stress](../qa/memory/verification.json) under the 9.6.0 image’s JDK. The test used **1, 8, 32 and 128 workers**, a **256 MiB JVM heap** and a **1 GiB container limit**. Every phase returned borrowed workspaces to zero. Peak reservations reached the 2 MiB limit. The process exited normally.

The Java 17 JMH smoke suite completed **44 cases** covering search keys, expansion at one and four changed spans, reused analyzers, multilingual batches, both preservation modes and cold initialization. A **30-second** paced Elasticsearch 7.17.3 server test passed multilingual indexing and search, adversarial analysis, expected rejection and recovery with no unexpected failures or client queue drops.

These smoke tests check functionality. Full-duration JMH, 30-minute stress, saturation and production tail latency remain unqualified for 0.2.0. Follow the [benchmark protocol](../benchmarks/README.md) on controlled, representative hardware before making performance claims.
