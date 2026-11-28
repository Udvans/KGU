require(MASS)
dev.new
par(mfrow=c(1,1))

analyze_clust <- function(x, y, clazz){
  k <- length(unique(clazz))
  clust <- kmeans(cbind(x, y), k)
  print(clust$totss)
  plot(x, y, col=as.factor(clazz))
  plot(x, y, col=as.factor(clust$cluster))
  points(clust$centers, col=1:length(clust$centers), pch=4, cex=2)
}

spam_data <- read.table("Lab_3/spambase.data",
                        sep = ",",
                        header = FALSE)

analyze_clust(spam_data[, 55], spam_data[, 56], spam_data[, 58])

n1 <- 1000
a1 <- c(1, -1)
r1 <- cbind(c(2, -1), c(-1, 2))

n2 <- 500
a2 <- c(4, -4)
r2 <- cbind(c(2, 0.1), c(0.1, 1))

dat <- rbind(mvrnorm(n1, a1, r1), mvrnorm(n2, a2, r2))
analyze_clust(dat[,1], dat[,2], c(rep(1, n1), rep(2, n2)))