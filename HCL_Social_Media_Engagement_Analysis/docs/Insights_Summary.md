# Insights Summary

**Important:** Every figure below is computed from the synthetic training dataset included in this repository. It is not a claim about real YouTube or Instagram performance.

## KPI snapshot

- Clean posts: **1,612**
- Posts with defined engagement rate: **1,600**
- Total views: **41,521,947**
- Total engagements (likes + comments + shares + saves): **2,732,139**
- Average post-level engagement rate: **6.37%**
- Weighted engagement rate: **6.58%**
- Viral-outlier posts flagged and retained: **32**
- Zero-view posts retained with blank ER: **12**

## Findings

- Best posting day by average post-level ER (minimum 50 posts): **Saturday** at **7.55%** across 242 posts.
- Best posting hour by average post-level ER (minimum 25 posts): **20:00** at **8.90%** across 59 posts.
- Highest-ranked content type: **Carousel** at **7.94%** average post-level ER.

## Content-type ranking

| Rank | Content type | Posts | Average post ER | Weighted ER |
|---:|---|---:|---:|---:|
| 1 | Carousel | 213 | 7.94% | 8.17% |
| 2 | Reel | 411 | 7.54% | 7.53% |
| 3 | Short | 367 | 6.78% | 7.02% |
| 4 | Image | 213 | 5.15% | 5.18% |
| 5 | Video | 396 | 4.58% | 4.67% |

## Category comparison

| Category | Posts | Average post ER |
|---|---:|---:|
| Entertainment | 765 | 6.40% |
| Sports | 835 | 6.33% |

## Interpretation and limitations

1. Average post-level ER gives every eligible post equal weight; weighted ER divides total engagements by total views and is dominated more by high-view posts.
2. Posting-day and posting-hour winners are descriptive patterns in generated data, not causal recommendations. Real campaigns should validate them using account-specific experiments.
3. Viral posts remain in the dataset and are marked with `is_viral_outlier = Y` so analysts can compare results with and without them.
4. Zero-view posts remain available for audit counts but are excluded from rate averages because their denominator is zero.
5. The results are for demonstrating a reproducible analytics workflow, not for making real social-media scheduling decisions.
