# The Invisible History

These are the complete automated scientific reviews of the preprint and its public calculations. The article rounds include the interactive explanation. They are independent readings of the material supplied in each round. They do not constitute journal peer review. The reports appear verbatim, so some passages refer to superseded wording and earlier files.

## What the readers saw

| Round | Paper | Article | Second model family |
|---|---|---|---|
| First | [02](02-paper.md) | [01](01-article.md) | |
| Second | [03](03-paper.md) | [04](04-article.md) | [05](05-independent.md) |
| Third | [06](06-paper.md) | [08](08-article.md), [09](09-article.md), [10](10-article.md) | [07](07-independent.md) |
| Fourth | Same manuscript | [12](12-article.md) | [11](11-independent.md) |
| Fifth | Same manuscript | [13](13-article.md), [15](15-article.md) | [14](14-independent.md) |
| Final | Same manuscript | [16](16-article.md) | [17](17-independent.md) |

The first two columns use GPT-6.3 Astra. The third uses Muse-Glimmer 1.5 30B Q8_0 offline. Each reading used a new context, with no access to tools, earlier reports or correspondence. The readers inspected the source and worked through the mathematics. The execution and rendering tests described here were performed separately.

## Changes after the first round

- **What the test excludes, 01.** A classical cycle can produce every joint distribution of the count and partner under the exchange rule. With unequal AB and AC rates and a positive BC rate, the converse fails. The page gives the maximum allowed by the determinant rule and the larger value the cycle permits. The test is one-sided.
- **What the maximum means, 02.** The two numbers in Section 6 are the forecasts that give the largest change between preparations with matching immediate rates. Fixing the BC rate alone poses a different question.
- **Executable inputs, 01 and 02.** The early exhibits lacked parts of the runnable tree. Later packets supply the source files, tests in their original directory, a checksum inventory and all numerical tables. The final numerical inventory includes the five output files. The full distribution adds typesetting assets, font licenses and the reports. Its own inventory covers those files as well.
- The abstract and examples distinguish a count of further misses from elapsed time. A run starting with two BC contacts can have further misses. Its probability is 1/9. The probability of exactly two misses before A participates is 2/27. The inputs now specify both starting rows and orientation probabilities. Exact interfaces reject floating-point and Boolean inputs. The final curve row gives a limit at a BC rate of one.

## Changes after the second round

- **Conjugation, 03 and 04.** The original PDF text extraction dropped the bar over a complex number. This can change a numerical answer. The paper now writes the operator `conj` explicitly. We inspected the rendered pages and found all four operators in the text extracted from the final PDF.
- **Input descriptions, 03 and 04.** The reference reader has an independent copy of the intended inputs. Tests verify the rows and contact transformation used for the calculations and reject six changed descriptions. The opening table and all four interactive histories were separately compared with an exact calculation of the wait probabilities.
- **Scope, 03 through 05.** The abstract specifies histories of BC contacts that restore the immediate rates. Section 2 uses squared moduli throughout. Corollary 6 starts with the rates of an existing preparation, which supplies the starting matrix required by Theorem 2.

## What changed in the article and reproduction command

- **Where the count starts, 09.** Compare the same two starting points each time. Beginning in rows 0 and 2, exactly one further miss gives C and B respectively. Beginning again in rows 0 and 2, exactly three further misses give B and C. Starting in rows 1 and 3 instead would give an even split after three further misses. The text now resets the count explicitly in both paragraphs.
- **Distributed files, 09.** The reproduction command now requires all five tables in the checksum inventory. After computing new results it passes both sets through the independent reader. In a separate copy, we changed the chance of B after two misses from 3/5 to 4/5 and recalculated the checksum. The standard command stopped at the changed row in `snapshots.csv`.
- **Which event the table describes, 10.** The checker matches the entire first caption at its table and verifies the label. A test changes the initial two BC encounters to exactly two misses before A participates. The altered caption fails even though every number in the document is unchanged. A separate browser test compares the four selectable rows, both opening rows and graph counts against exact fractions.
- **Physical interpretation and sources, 11.** The abstract and Section 8 state the conditional scope. The contact rule is a premise. The bibliography gives the earlier specification and context on absorption, lumpability and open quantum walks. The proofs here require no conclusion from those works. No empirical test or priority finding is asserted.
- **Execution and typesetting, 11.** The [run log](RUN.txt) reports the numerical inventory, isolated tests and comparisons with the supplied files. The output folder is represented by a placeholder. The full package contains the institute mark and fonts. Reports 14 and 15 received the asset inventory and the log from the fifth round. Reports 16 and 17 received the inventory and the final log. The binary assets are separate from the numerical calculation.
- **Scope, 12.** The exclusion in Section 8 concerns equations (1) and (2) together. A different update can change which two-contact probabilities are possible even at the same starting rates. The classical bound uses a constant BC probability and the sign reversal of the AB and AC imbalance after two misses. The four positions are transient when A eventually meets someone. B and C are the two exit labels.
- **Matching all the rates, 13.** The [supplemental test](verify_scope.py) examines the assumptions at their statements. It rejects eight substitutions, including matching only the BC probability in Theorems 4 and 5, changing the specified starting preparation in Theorem 3, dropping the fixed rates in Corollary 6 and swapping odd for even in the caption of Table 3. Rows 1 and 3 of the interactive table give a gap of 3/5 despite a shared BC rate of 1/3. That would violate the 1/5 bound under the weaker premise. Run `python3 -I -S -B referee/verify_scope.py` from the paper folder. Report 15 examined this as a separate test.
- **The endpoint, 14.** Section 3 specifies a BC probability below one for the remainder of the analysis, including the distances in Theorem 5. The supplemental test rejects changing this condition to include one. If BC is certain, the process never reaches either exit.
- **One reproduction command, 15.** The final runner requires `referee/verify_scope.py` in the checksum inventory, copies it to an isolated folder, and runs it after the 20 tests. The [execution log](RUN.txt) includes all eight rejected statements and the numerical counterexample. The article now marks the row for the next BC meeting and shows where its forecast enters the sum.
- **What the web page displays, 16.** We test the page separately so the numerical reproduction needs only Python. The browser tests compare both static tables, all four selections, their partner probabilities after another BC meeting and the shares in the drawing with exact fractions. For a direct comparison with `encounters.py`, we also loaded the compiled page with and without JavaScript in Chromium. Starting from `run(I)`, rows 0 through 3 must give B 32, 16, 48 and 64 shares out of 80. Another BC meeting advances to the next value, with 32 after 64. Starting from `run(Z(1, -2))`, the text must place the boundary (38 + √5)/49 between 40/49 and 41/49. The browser tests run outside the calculation folder. The article link in the [instructions](../README.md) opens the working example.
- **Scope of the conclusions, 17.** In Theorem 3 the question is whether some finite sequence of misses restores all three rates while changing the partner forecast. For a particular sequence the table in Section 5 gives the test by length modulo four. Section 3's restriction on the BC probability applies through Corollary 6. The four positions and two exits can reproduce every waiting and partner distribution from the specified exchange rule. The unequal example shows why that implication runs in only one direction. The code tests the numerical examples and text. The manuscript gives the proofs.
- The manuscript and computed values are identical from round three onward. Round four adds the check of the distributed files to the default command and spells out the conditional transition probabilities in the README. Round five adds the caption comparison and its mutation test. The web code is included in the article rounds.

## Final verification

The [numerical inventory](NUMERICAL-SHA256SUMS.txt) identifies the final manuscript, programs, test file, and data inspected together. To verify it from the parent folder, run `sha256sum -c referee/NUMERICAL-SHA256SUMS.txt`. Use the [instructions](../README.md) for the full distribution. We ran the isolated reproduction, including 20 tests, eight substitutions, the source comparisons and all 602 curve entries. We also compared the five supplied files byte for byte with that fresh output. To repeat the comparison, run the following from the calculation folder after the reproduction command in the README.

```sh
python3 -I -S -B check_paper.py --verify-data generated
for file in generated/*.csv generated/results.json
do
  cmp "$file" "/tmp/invisible-history-run/${file##*/}" || exit 1
done
```

The PDF builds with the fonts and institute mark in this distribution. Those binaries were outside the text packets. The paper round included all eight rendered pages.

The article now distinguishes selecting runs that began with two BC meetings from choosing a different initial preparation. The examples in Table 3 refer to the specific two snapshots in Table 1. Their hidden coordinates are −1/3 and +1/3. Other choices at equal immediate probabilities need not give certain outcomes at odd waits. The bound for the classical comparison in Section 8 uses its four-position cycle. The comparison ends when A takes part for the first time.

The law is a conditional transition rule evaluated at the current matrix after each history. The state attributed to A in the example is A's amplitude row. The forecast concerns rates for which A eventually takes part. If BC has probability one, A has no next partner. The proof and the numerical comparisons assume the specified contact rule. A laboratory test would require a reproducible preparation, observations of the pairs and an analysis of sampling error.
