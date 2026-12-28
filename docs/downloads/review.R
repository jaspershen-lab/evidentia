# Synthetic exercise. Inspect as text only. The pairing needs review.
data <- read.csv("visits.csv")
x <- subset(data, arm == "pre")
y <- subset(data, arm == "post")
t.test(x$score, y$score, paired = TRUE)
