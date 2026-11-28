dev.new()
par(mfrow=c(1,1))

analyze_regression <- function(x, y){
  model <- lm(y ~ x)
  print(summary(model))
  plot(x, y)
  abline(model)
}

spam_data <- read.table("Lab_2/spambase.data",
                        sep = ",",
                        header = FALSE)
analyze_regression(spam_data[, 55], spam_data[, 56])

n <- 100
a <- -10
b <- 0.5
s2 <- 0.01
x <- seq(0.0, 1.0, length=n)
y <- a * x + b + rnorm(n, 0, s2)
analyze_regression(x, y)