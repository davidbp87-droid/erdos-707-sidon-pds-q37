# Submission — Erdős #707 finite partial

Hola: envío a nombre de David Balsa (davidbp87@gmail.com), consentimiento
publicación sí.

#707 parcial ($1000 prize problem; main statement already disproved by
Alexeev–Mixon/Hall, size-4 case open): exact embeddability census for
the 401 four-element Sidon sets {0,a,b,d}, d≤20, up to
translation/reflection, in perfect difference sets of every prime-power
order q≤37, extending David's VERIFIED m≤11 census (6iqfuf).
Counts q=13,16,17,19,23,25,27,29,31,32,37:
64, 17, 109, 71, 100, 29, 43, 90, 72, 20, 67 (of 401).
Of the 137 sets embedding for no q≤11, exactly 20 embed for no prime
power q≤37 (listed in README). Supplementary Singer-only counts for
q=41..71 leave exactly three sets embedding in no Singer PDS tested:
{0,1,3,11}, {0,1,4,11} (Mueller, known all q) and {0,4,7,13}.

Method: Singer difference sets via trace-zero exponents in GF(p^{3e}),
affine-orbit test uS+t⊆D_q, witness PDS recorded for every yes
(1885 witnesses, all directly checked). No answers for q≤37 rest on
Huang–Schmidt (2009) uniqueness of cyclic projective planes of order
≤37, cited not reproved; yes answers unconditional. Prior work
declared: Alexeev–Mixon, Hall, Sawin, Mueller, Tong Niu
arXiv:2604.25214 (withdrawn), own m≤11 census reproduced exactly.
Independent reverse affine-enumeration agrees 401/401 for
q=13,16,17,19; negative controls and clean-copy run PASS.
No complete solution, not prize-eligible; nothing claimed for q>71
or non-Singer PDS of order >37.

Repo: https://github.com/davidbp87-droid/erdos-707-sidon-pds-q37
Commit: adcf7380277b386cd538b6b24f2d6ea71e0cfe3a (package; this file updated in follow-up commit)

Divulgación IA: Muse (Meta) Spark 1.3 produjo el trabajo; David
autorizó y no comprobó personalmente las matemáticas; sin peer review.
Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes.
