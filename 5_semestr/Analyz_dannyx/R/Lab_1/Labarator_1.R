require(MASS)
dev.new()
par(mfrow=c(1,1))

analyze_cor <- function(x, y){
  print(cor.test(x, y))
  plot(x, y)
}

spam_data <- read.table("Lab_1/spambase.data",
                        sep = ",",
                        header = FALSE)

analyze_cor(spam_data[, 55], spam_data[, 56])

n <- 100
a <- c(1, -1)
r <- cbind(c(4, 4), c(4, 9))
dat <- mvrnorm(n, a, r)
analyze_cor(dat[,1], dat[,2])