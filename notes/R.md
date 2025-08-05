# 📊 R Programming Concepts Checklist

## ✅ General Programming Concepts

### 🔤 Basics

- [ ] 🟢 Variables and assignment (`<-`, `=`, `->`)
- [ ] 🔢 Data types (numeric, integer, character, logical, complex)
- [ ] ➕ Operators (`+`, `-`, `*`, `/`, `^`, `%%`, `%/%`)
- [ ] 📥 Input (`readline()`, `scan()`)
- [ ] 📤 Output (`print()`, `cat()`, `paste()`)

```r
# Variable assignment
x <- 5           # Preferred assignment
y = 10           # Also valid
15 -> z          # Right assignment

# Data types
num_var <- 3.14         # numeric
int_var <- 5L           # integer (note the L)
char_var <- "Hello"     # character
bool_var <- TRUE        # logical
complex_var <- 3+4i     # complex

# Basic operations
result <- x + y * z
cat("Result:", result, "\n")
print(paste("Hello", char_var))
```

### 🔁 Control Flow

- [ ] 🔀 `if`, `else if`, `else` statements
- [ ] 🔁 `for` loops
- [ ] 🔄 `while` loops
- [ ] 🛑 `break`, `next`

```r
# Conditional statements
age <- 25
if (age >= 18) {
  print("Adult")
} else if (age >= 13) {
  print("Teenager")
} else {
  print("Child")
}

# For loops
for (i in 1:5) {
  print(paste("Iteration:", i))
}

# While loops
count <- 1
while (count <= 3) {
  print(count)
  count <- count + 1
}

# Loop control
for (i in 1:10) {
  if (i == 3) next    # skip to next iteration
  if (i == 8) break   # exit loop
  print(i)
}
```

### 🧰 Functions

- [ ] 🏗️ Define functions with `function()`
- [ ] 🎯 Parameters & Arguments
- [ ] 🔙 Return values (`return()` or last expression)
- [ ] 🧭 Scope: Global vs Local environments

```r
# Basic function
add_numbers <- function(a, b) {
  result <- a + b
  return(result)  # or just: a + b
}

# Function with default parameters
greet <- function(name, greeting = "Hello") {
  paste(greeting, name)
}

# Functions with multiple return values
calculate_stats <- function(x) {
  list(
    mean = mean(x),
    median = median(x),
    sd = sd(x)
  )
}

# Usage
sum_result <- add_numbers(5, 3)
message <- greet("Alice")
stats <- calculate_stats(c(1, 2, 3, 4, 5))
```

### 📦 Data Structures

- [ ] 📊 Vectors (atomic vectors)
- [ ] 📋 Lists
- [ ] 🔢 Matrices
- [ ] 📑 Data frames
- [ ] 🏷️ Factors
- [ ] 🔗 Arrays

```r
# Vectors
numeric_vec <- c(1, 2, 3, 4, 5)
char_vec <- c("a", "b", "c")
logical_vec <- c(TRUE, FALSE, TRUE)

# Lists (can contain different types)
my_list <- list(
  numbers = c(1, 2, 3),
  text = "Hello",
  matrix = matrix(1:4, nrow = 2)
)

# Matrices
mat <- matrix(1:12, nrow = 3, ncol = 4)
print(mat)

# Data frames
df <- data.frame(
  name = c("Alice", "Bob", "Charlie"),
  age = c(25, 30, 35),
  married = c(TRUE, FALSE, TRUE)
)

# Factors (categorical data)
categories <- factor(c("A", "B", "A", "C", "B"))
```

---

## 📊 R-Specific Concepts

### 🐛 Error Handling

- [ ] ⚠️ `try()`, `tryCatch()`
- [ ] ✅ Warning handling
- [ ] 🚫 `stop()` for custom errors

```r
# Basic try
result <- try({
  x <- 10 / 0
  print(x)
}, silent = TRUE)

if (inherits(result, "try-error")) {
  print("An error occurred")
}

# tryCatch for comprehensive error handling
safe_divide <- function(a, b) {
  tryCatch({
    if (b == 0) stop("Division by zero!")
    return(a / b)
  },
  error = function(e) {
    cat("Error:", e$message, "\n")
    return(NA)
  },
  warning = function(w) {
    cat("Warning:", w$message, "\n")
  },
  finally = {
    cat("Operation completed\n")
  })
}

# Custom error function
validate_positive <- function(x) {
  if (x <= 0) {
    stop("Value must be positive")
  }
  return(x)
}
```

### 📦 Packages & Libraries

- [ ] 📥 `library()`, `require()`, `install.packages()`
- [ ] 🧰 Use built-in packages (base, stats, utils)
- [ ] ✍️ Create your own package

```r
# Install and load packages
install.packages("dplyr")
library(dplyr)

# Check if package is installed
if (!require(ggplot2)) {
  install.packages("ggplot2")
  library(ggplot2)
}

# Load multiple packages
packages <- c("dplyr", "ggplot2", "tidyr")
lapply(packages, library, character.only = TRUE)

# View loaded packages
search()

# Package namespace
dplyr::filter(mtcars, mpg > 20)
```

### 🧱 Object-Oriented Programming (S3/S4/R6)

- [ ] 🏗️ S3 classes (simple)
- [ ] 🔧 S4 classes (formal)
- [ ] 🎯 R6 classes (reference)
- [ ] 🎭 Method dispatch
- [ ] 🔍 Generic functions

```r
# S3 Classes (Simple OOP)
# Create a person object
create_person <- function(name, age) {
  person <- list(name = name, age = age)
  class(person) <- "person"
  return(person)
}

# S3 Method
print.person <- function(x, ...) {
  cat("Person: ", x$name, " (age: ", x$age, ")\n", sep = "")
}

# Usage
alice <- create_person("Alice", 30)
print(alice)

# S4 Classes (Formal OOP)
setClass("Student",
  slots = list(
    name = "character",
    age = "numeric",
    grades = "numeric"
  )
)

# S4 Constructor
new_student <- function(name, age, grades) {
  new("Student", name = name, age = age, grades = grades)
}

# S4 Method
setMethod("show", "Student", function(object) {
  cat("Student:", object@name, "\n")
  cat("Age:", object@age, "\n")
  cat("Average Grade:", mean(object@grades), "\n")
})

# R6 Classes (Reference classes)
library(R6)

PersonR6 <- R6Class("PersonR6",
  public = list(
    name = NULL,
    age = NULL,
    initialize = function(name, age) {
      self$name <- name
      self$age <- age
    },
    greet = function() {
      cat("Hello, I'm", self$name, "\n")
    }
  )
)

# Usage
bob <- PersonR6$new("Bob", 25)
bob$greet()
```

### 📜 File I/O & Data Import/Export

- [ ] 📄 Read/write CSV (`read.csv()`, `write.csv()`)
- [ ] 📊 Excel files (`readxl`, `writexl`)
- [ ] 🗄️ Database connections (`DBI`, `RSQLite`)
- [ ] 🌐 Web scraping (`rvest`, `httr`)

```r
# CSV operations
data <- data.frame(x = 1:5, y = letters[1:5])
write.csv(data, "output.csv", row.names = FALSE)
loaded_data <- read.csv("output.csv")

# Excel files (requires readxl package)
library(readxl)
# excel_data <- read_excel("data.xlsx", sheet = 1)

# Text files
writeLines(c("Line 1", "Line 2", "Line 3"), "sample.txt")
text_data <- readLines("sample.txt")

# JSON data (requires jsonlite)
library(jsonlite)
json_data <- toJSON(data, pretty = TRUE)
parsed_data <- fromJSON(json_data)

# Database example (SQLite)
library(DBI)
library(RSQLite)
con <- dbConnect(RSQLite::SQLite(), ":memory:")
dbWriteTable(con, "mtcars", mtcars)
result <- dbGetQuery(con, "SELECT * FROM mtcars WHERE mpg > 20")
dbDisconnect(con)
```

### 🔄 Apply Family & Functional Programming

- [ ] 🗺️ `apply()`, `lapply()`, `sapply()`, `mapply()`
- [ ] 🧹 `Filter()`, `Map()`, `Reduce()`
- [ ] ⚡ Vectorization concepts

```r
# apply() - for matrices/arrays
mat <- matrix(1:12, nrow = 3)
row_sums <- apply(mat, 1, sum)    # Sum by rows
col_means <- apply(mat, 2, mean)  # Mean by columns

# lapply() - returns list
numbers <- list(a = 1:3, b = 4:6, c = 7:9)
sums <- lapply(numbers, sum)

# sapply() - simplified lapply
means <- sapply(numbers, mean)

# mapply() - multivariate apply
mapply(function(x, y) x + y, 1:3, 4:6)

# Functional programming
data <- c(1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

# Filter even numbers
evens <- Filter(function(x) x %% 2 == 0, data)

# Map function over data
squares <- Map(function(x) x^2, data)

# Reduce to single value
sum_all <- Reduce("+", data)

# Anonymous functions
result <- sapply(1:5, function(x) x^2 + 2*x + 1)
```

### 📈 Data Manipulation (dplyr/tidyverse)

- [ ] 🔍 `filter()`, `select()`, `arrange()`
- [ ] 🔄 `mutate()`, `summarise()`, `group_by()`
- [ ] 🔗 Pipe operator (`%>%`, `|>`)

```r
library(dplyr)

# Basic dplyr operations
result <- mtcars %>%
  filter(mpg > 20) %>%
  select(mpg, hp, wt) %>%
  arrange(desc(mpg)) %>%
  mutate(
    hp_per_weight = hp / wt,
    efficiency = ifelse(mpg > 25, "High", "Normal")
  )

# Group operations
summary_stats <- mtcars %>%
  group_by(cyl) %>%
  summarise(
    avg_mpg = mean(mpg),
    avg_hp = mean(hp),
    count = n(),
    .groups = 'drop'
  )

# Data reshaping
library(tidyr)
wide_data <- data.frame(
  id = 1:3,
  A = c(1, 2, 3),
  B = c(4, 5, 6)
)

long_data <- wide_data %>%
  pivot_longer(cols = c(A, B), names_to = "variable", values_to = "value")

back_to_wide <- long_data %>%
  pivot_wider(names_from = variable, values_from = value)
```

### 📊 Statistical Analysis & Modeling

- [ ] 📈 Descriptive statistics
- [ ] 🧪 Hypothesis testing
- [ ] 📉 Linear/Logistic regression
- [ ] 🎯 Model validation

```r
# Descriptive statistics
data(mtcars)
summary(mtcars)
cor(mtcars$mpg, mtcars$hp)

# Hypothesis testing
# t-test
t.test(mtcars$mpg[mtcars$am == 0], mtcars$mpg[mtcars$am == 1])

# chi-square test
chisq.test(table(mtcars$cyl, mtcars$am))

# Linear regression
model <- lm(mpg ~ hp + wt, data = mtcars)
summary(model)

# Model predictions
new_data <- data.frame(hp = 150, wt = 3.0)
prediction <- predict(model, new_data)

# Logistic regression
mtcars$high_mpg <- ifelse(mtcars$mpg > median(mtcars$mpg), 1, 0)
logistic_model <- glm(high_mpg ~ hp + wt, data = mtcars, family = binomial)
summary(logistic_model)

# ANOVA
aov_model <- aov(mpg ~ factor(cyl), data = mtcars)
summary(aov_model)
```

### 🎨 Data Visualization (ggplot2)

- [ ] 📊 Basic plots (`geom_point()`, `geom_line()`, `geom_bar()`)
- [ ] 🎨 Aesthetics (`aes()`)
- [ ] 📑 Faceting (`facet_wrap()`, `facet_grid()`)
- [ ] 🎯 Customization (themes, scales)

```r
library(ggplot2)

# Basic scatter plot
p1 <- ggplot(mtcars, aes(x = hp, y = mpg)) +
  geom_point(aes(color = factor(cyl))) +
  geom_smooth(method = "lm") +
  labs(title = "MPG vs Horsepower", 
       x = "Horsepower", 
       y = "Miles per Gallon",
       color = "Cylinders")

# Bar plot
p2 <- ggplot(mtcars, aes(x = factor(cyl))) +
  geom_bar(aes(fill = factor(cyl))) +
  labs(title = "Distribution of Cylinder Counts")

# Faceted plot
p3 <- ggplot(mtcars, aes(x = hp, y = mpg)) +
  geom_point() +
  facet_wrap(~cyl) +
  theme_minimal()

# Customized plot
p4 <- ggplot(mtcars, aes(x = wt, y = mpg)) +
  geom_point(size = 3, alpha = 0.7) +
  theme_classic() +
  scale_x_continuous(breaks = seq(1, 6, 1)) +
  scale_y_continuous(breaks = seq(10, 35, 5))

print(p1)
```

### 🧪 Debugging & Testing

- [ ] 🧷 `stopifnot()` assertions
- [ ] ✅ `testthat` package
- [ ] 🐞 `browser()`, `debug()`

```r
# Assertions with stopifnot
calculate_mean <- function(x) {
  stopifnot(is.numeric(x))
  stopifnot(length(x) > 0)
  stopifnot(!all(is.na(x)))
  
  return(mean(x, na.rm = TRUE))
}

# Debugging with browser()
debug_function <- function(x, y) {
  browser()  # Debugger will pause here
  result <- x + y
  return(result)
}

# Testing with testthat
library(testthat)

test_that("calculate_mean works correctly", {
  expect_equal(calculate_mean(c(1, 2, 3)), 2)
  expect_equal(calculate_mean(c(1, 2, 3, NA)), 2)
  expect_error(calculate_mean("not numeric"))
  expect_error(calculate_mean(numeric(0)))
})

# Custom test function
test_add_function <- function() {
  add <- function(a, b) a + b
  
  # Test cases
  cat("Testing add function...\n")
  
  if (add(2, 3) == 5) {
    cat("✓ Test 1 passed\n")
  } else {
    cat("✗ Test 1 failed\n")
  }
  
  if (add(-1, 1) == 0) {
    cat("✓ Test 2 passed\n")
  } else {
    cat("✗ Test 2 failed\n")
  }
}

test_add_function()
```

### 🔁 Recursion

- [ ] 🔄 Define recursive functions
- [ ] ⚓ Base and recursive cases

```r
# Factorial function
factorial <- function(n) {
  # Base case
  if (n <= 1) {
    return(1)
  }
  # Recursive case
  return(n * factorial(n - 1))
}

# Fibonacci sequence
fibonacci <- function(n) {
  # Base cases
  if (n <= 1) {
    return(n)
  }
  # Recursive case
  return(fibonacci(n - 1) + fibonacci(n - 2))
}

# Tree traversal (recursive list processing)
process_nested_list <- function(lst) {
  result <- list()
  
  for (i in seq_along(lst)) {
    if (is.list(lst[[i]])) {
      # Recursive case: process nested list
      result[[i]] <- process_nested_list(lst[[i]])
    } else {
      # Base case: process single element
      result[[i]] <- lst[[i]] * 2
    }
  }
  
  return(result)
}

# Example usage
nested <- list(1, list(2, 3), list(list(4, 5), 6))
processed <- process_nested_list(nested)

# Recursive directory listing
list_files_recursive <- function(path) {
  files <- list.files(path, full.names = TRUE)
  result <- character(0)
  
  for (file in files) {
    if (dir.exists(file)) {
      # Recursive case: it's a directory
      result <- c(result, list_files_recursive(file))
    } else {
      # Base case: it's a file
      result <- c(result, file)
    }
  }
  
  return(result)
}
```

### 🌊 Environments & Scoping

- [ ] 🌍 Global environment
- [ ] 🏠 Function environments
- [ ] 🔍 Environment exploration
- [ ] 📦 Package environments

```r
# Global vs local environments
global_var <- "I'm global"

demo_scope <- function() {
  local_var <- "I'm local"
  global_var <- "I'm local too"  # This shadows the global
  
  cat("Inside function:\n")
  cat("local_var:", local_var, "\n")
  cat("global_var:", global_var, "\n")
  
  # Access global explicitly
  cat("Global global_var:", get("global_var", envir = .GlobalEnv), "\n")
}

demo_scope()
cat("Outside function - global_var:", global_var, "\n")

# Environment functions
current_env <- environment()
parent_env <- parent.env(current_env)

# List objects in environment
ls()  # Current environment
ls(envir = .GlobalEnv)  # Global environment

# Environment assignment
my_env <- new.env()
my_env$x <- 10
my_env$y <- 20

# Check if object exists
exists("global_var")
exists("nonexistent_var")

# Search path
search()
```

### 🧩 Advanced Data Structures & Packages

- [ ] 📊 data.table (high-performance data manipulation)
- [ ] 🕸️ igraph (network analysis)
- [ ] 📅 lubridate (date/time handling)
- [ ] 🧵 stringr (string manipulation)

```r
# data.table (high performance)
library(data.table)
dt <- data.table(
  id = 1:1000000,
  group = sample(letters[1:5], 1000000, replace = TRUE),
  value = rnorm(1000000)
)

# Fast aggregation
result <- dt[, .(mean_value = mean(value), count = .N), by = group]

# String manipulation with stringr
library(stringr)
text <- c("Hello World", "R Programming", "Data Science")

# String operations
str_length(text)
str_to_upper(text)
str_extract(text, "\\w+")  # Extract first word
str_replace(text, "\\s+", "_")  # Replace spaces with underscores

# Date handling with lubridate
library(lubridate)
dates <- c("2023-01-15", "2023-02-20", "2023-03-10")
parsed_dates <- ymd(dates)

# Date arithmetic
date_plus_month <- parsed_dates + months(1)
days_difference <- today() - parsed_dates

# Network analysis with igraph
library(igraph)
edges <- data.frame(
  from = c("A", "A", "B", "C"),
  to = c("B", "C", "C", "D")
)

graph <- graph_from_data_frame(edges, directed = TRUE)
plot(graph)

# Network metrics
degree(graph)
betweenness(graph)
```

---

## 📚 Popular R Packages to Explore

> *(Essential for data science and analysis)*

- [ ] 📊 tidyverse (data manipulation ecosystem)
- [ ] 📈 ggplot2 (data visualization)
- [ ] 🧮 dplyr (data manipulation)
- [ ] 🔄 tidyr (data reshaping)
- [ ] 📅 lubridate (date/time)
- [ ] 🧵 stringr (string manipulation)
- [ ] 📖 readr (data import)
- [ ] 🤖 caret (machine learning)
- [ ] 🧠 randomForest (random forest algorithm)
- [ ] 📊 plotly (interactive plots)
- [ ] 🗺️ leaflet (interactive maps)
- [ ] 📑 knitr/rmarkdown (reports)
- [ ] 🌐 shiny (web applications)
- [ ] ⚡ data.table (high-performance data)

---

📝 **Tip**: Use `[x]` to check off completed topics and track your progress in R programming!
