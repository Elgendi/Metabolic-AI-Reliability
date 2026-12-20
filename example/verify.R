# Base R check of the supplied synthetic records. Run from the project root.
d <- read.csv("example/records.csv")
y <- d$outcome
p <- d$baseline_probability
q <- d$shifted_probability
stopifnot(nrow(d) == 900, all(y %in% 0:1), sum(y) == 200,
          length(unique(d$synthetic_id)) == 900,
          max(abs(q - 2*p/(1+p))) < 1e-12)

metrics <- function(score, threshold = 0.20) {
  positive <- y == 1
  n1 <- sum(positive)
  n0 <- sum(!positive)
  # Mann-Whitney form of AUROC with average ranks for ties.
  auc <- (sum(rank(score, ties.method = "average")[positive]) -
          n1*(n1+1)/2)/(n1*n0)
  selected <- score >= threshold
  tp <- sum(selected & positive)
  fp <- sum(selected & !positive)
  c(AUROC = auc, mean_risk = mean(score), Brier = mean((score-y)^2),
    selected = sum(selected), TP = tp, FP = fp,
    net_benefit = (tp-fp*threshold/(1-threshold))/length(y))
}
result <- cbind(baseline = metrics(p), shifted = metrics(q))
expected <- cbind(c(0.7771,0.2222,0.1428,400,156,244,0.1056),
                  c(0.7771,0.3327,0.1576,600,184,416,0.0889))
print(round(result, 4))
stopifnot(all(round(result, 4) == expected))
message("All seven rows match Table 1.")
