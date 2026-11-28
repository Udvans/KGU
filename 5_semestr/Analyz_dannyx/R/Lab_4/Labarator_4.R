require(class)
require(MASS)
require(rgl)

plot_points <- function(train, test, clazz.train, clazz.test){
  open3d()

  colors_train <- ifelse(clazz.train == 1, "red", "blue")
  colors_test <- ifelse(clazz.test == 1, "red", "blue")

  plot3d(train[, 1], train[, 2], train[, 3], col=colors_train, type='p', size=5, add=FALSE)
  plot3d(test[, 1], test[, 2], test[, 3], col=colors_test, type='s', size=1, add=TRUE)
}

analyze_knn <- function(dat, clazz){
  n <- nrow(dat)
  rnd.num <- sample(1 : n)
  train.num <- rnd.num[1 : (n %/% 2)]
  test.num <- rnd.num[(n %/% 2 + 1) : n]
  train <- dat[train.num,]
  test <- dat[test.num,]
  clazz.train <- clazz[train.num]
  clazz.test <- clazz[test.num]
  clazz.knn <- knn(train, test, clazz.train)
  print(sum(clazz.test != clazz.knn) / n)
  plot_points(train, test, clazz.train, clazz.test)
  plot_points(train, test, clazz.train, clazz.knn)
}


spam_data <- read.table("Lab_4/spambase.data",
                        sep = ",",
                        header = FALSE)

analyze_knn(cbind(spam_data[, 55], spam_data[, 56], spam_data[, 57]), unclass(spam_data[, 58]))

n1 <- 1000
a1 <- c(5, 3, 7)
r1 <- cbind(c(2, 1, 1), c(1, 4, 1.4), c(1, 1.4, 2))

n2 <- 500
a2 <- c(1, 7, 11)
r2 <- cbind(c(2, -1, 1), c(-1, 3, -1), c(1, -1, 3))

dat <- rbind(mvrnorm(n1, a1, r1), mvrnorm(n2, a2, r2))

analyze_knn(dat, c(rep(1, n1), rep(2, n2)))