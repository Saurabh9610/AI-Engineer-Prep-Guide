# **Topic 39: Statistics for Business Analytics**

Statistics is an essential skill for an AI Engineer working with business analytics, machine learning, dashboards, model evaluation and automated decision-making.

In the previous topic, we learned how to explore data using EDA. Now we will learn how to determine whether the patterns we discover are meaningful, reliable or simply the result of random variation.

For example, suppose you evaluate two LLMs:

| Metric              | Model A | Model B |
| ------------------- | ------- | ------- |
| Documents evaluated | 100     | 100     |
| Correct extractions | 90      | 93      |
| Accuracy            | 90%     | 93%     |

Can you confidently conclude that Model B is better?

Not necessarily. The difference could be due to sampling variability.

Statistics helps us answer such questions.

# **Part A: Statistics Fundamentals**

## **39.1 What is statistics?**

Statistics is the science of collecting, organizing, analyzing and interpreting data while accounting for uncertainty.

There are two major branches.

**Descriptive statistics**

Describe the available data.

Mean, median, mode, variance, percentiles, standard deviation and distributions.

**Example**

Average LLM response time is 5 seconds.

**Inferential statistics**

Draw conclusions beyond the observed sample.

Confidence intervals, hypothesis testing, statistical estimation and regression.

**Example**

Estimate whether a new LLM is faster across future requests.

## **39.2 Population vs sample**

Suppose your judicial database contains 10 lakh documents.

You randomly select 1,000 documents to evaluate extraction accuracy.

Conceptual representation of selecting a subset from a larger population.

| Population                       | Sample                       |
| -------------------------------- | ---------------------------- |
| Entire group of interest         | Subset of the population     |
| 10 lakh judicial documents       | 1,000 selected documents     |
| Population parameter             | Sample statistic             |
| Population mean: μ               | Sample mean: x̄              |
| Population standard deviation: σ | Sample standard deviation: s |

The objective of inferential statistics is to use sample information to estimate population characteristics.

## **39.3 Parameter vs statistic**

| Parameter                                           | Statistic                                 |
| --------------------------------------------------- | ----------------------------------------- |
| Describes a population                              | Describes a sample                        |
| Actual extraction accuracy across 10 lakh documents | Accuracy across 1,000 evaluated documents |
| Often unknown                                       | Calculated from available observations    |

If 950 of your 1,000 sampled documents are extracted correctly, the sample accuracy is 95%.

The true population accuracy may be different.

# **Part B: Sampling Techniques**

## **39.4 Why is sampling necessary?**

Evaluating every document manually can be expensive.

Suppose manually validating one document costs ₹20.

| Evaluation size   | Cost     |
| ----------------- | -------- |
| 10 lakh documents | ₹2 crore |
| 10,000 documents  | ₹2 lakh  |
| 1,000 documents   | ₹20,000  |

Statistical sampling allows you to estimate performance without evaluating every record, provided the sampling methodology is appropriate.

## **39.5 Types of sampling**

| Sampling technique     | Meaning                                      | Example                                            |
| ---------------------- | -------------------------------------------- | -------------------------------------------------- |
| Simple random sampling | Randomly select observations                 | Select 1,000 random documents                      |
| Stratified sampling    | Sample within defined subgroups              | Select documents from every court                  |
| Systematic sampling    | Select every kth record after a random start | Select every 100th document                        |
| Cluster sampling       | Randomly select groups of observations       | Select several courts and evaluate their documents |
| Convenience sampling   | Select easily available observations         | Test only recently downloaded PDFs                 |
| Purposive sampling     | Select records with specific characteristics | Test unusually large legal documents               |

### **Simple random vs stratified sampling**

**Simple random**

Select randomly across the dataset.

**Stratified**

Select observations within each defined subgroup.

## **39.6 Stratified sampling using Python**

Suppose your judicial dataset contains digital PDFs, scanned PDFs and HTML documents.

```
sample = (    df.groupby("document_type", group_keys=False)    .sample(frac=0.01, random_state=42))
```

This selects approximately 1% of observations from each document type.

For very small groups, explicitly ensure adequate sample sizes. If you deliberately oversample rare groups, use appropriate weighting when estimating overall population performance.

## **39.7 Sampling bias**

Sampling bias occurs when the selected sample systematically misrepresents the population.

Suppose your evaluation dataset contains only clean digital PDFs, while 40% of your actual documents are scanned PDFs.

Your measured extraction accuracy may overestimate real-world performance.

Other important biases include:

| Bias              | Meaning                                                           |
| ----------------- | ----------------------------------------------------------------- |
| Selection bias    | Certain observations are more likely to be selected               |
| Survivorship bias | Only successful or surviving observations are analyzed            |
| Nonresponse bias  | Respondents differ from nonrespondents                            |
| Measurement bias  | The measurement process systematically distorts results           |
| Confirmation bias | Analysts selectively favor evidence supporting their expectations |

Increasing sample size does not automatically eliminate systematic bias.

# **Part C: Probability Fundamentals**

## **39.8 What is probability?**

Probability measures the likelihood of an event.

\\[ 0\leq P(A)\leq1 \\]

Suppose 950 out of 1,000 representative document-processing jobs succeed.

The estimated probability of success is:

\\[ P(Success)=\frac{950}{1000}=0.95 \\]

The estimated probability of failure is:

\\[ P(Failure)=1-0.95=0.05 \\]

## **39.9 Independent vs dependent events**

Independent events do not change each other's probabilities.

For independent events:

\\[ P(A\cap B)=P(A)\times P(B) \\]

Suppose two independent extraction stages each have a 95% probability of success.

The probability that both succeed is:

\\[ 0.95\times0.95=90.25\\% \\]

In actual AI systems, failures may be dependent. A provider outage can cause thousands of requests to fail together.

## **39.10 Conditional probability**

Conditional probability measures the probability of an event given that another event has occurred.

\\[ P(A|B)=\frac{P(A\cap B)}{P(B)} \\]

Suppose your extraction results are:

| Document type | Successful | Failed | Total |
| ------------- | ---------- | ------ | ----- |
| Digital PDF   | 760        | 40     | 800   |
| Scanned PDF   | 140        | 60     | 200   |
| Total         | 900        | 100    | 1,000 |

The overall failure probability is 10%.

However:

\\[ P(Failure|Scanned)=60/200=30\\% \\]

\\[ P(Failure|Digital)=40/800=5\\% \\]

Scanned documents have a substantially higher observed failure rate.

# **Part D: Bayes' Theorem**

## **39.11 What is Bayes' theorem?**

Bayes' theorem allows us to update the probability of an event after receiving new evidence.

\\[ P(A|B)=\frac{P(B|A)P(A)}{P(B)} \\]

| Term       | Meaning                                         |
| ---------- | ----------------------------------------------- |
| Prior      | Probability before observing new evidence       |
| Likelihood | Probability of the evidence under a hypothesis  |
| Posterior  | Updated probability after observing evidence    |
| Evidence   | Overall probability of the observed information |

### **Practical example: AI document classification**

Using the previous dataset, suppose a document has failed processing.

What is the probability that it is a scanned PDF?

We know:

\\[ P(Scanned)=0.20 \\]

\\[ P(Failure|Scanned)=0.30 \\]

\\[ P(Failure)=0.10 \\]

Applying Bayes' theorem:

\\[ P(Scanned|Failure)= \frac{0.30\times0.20}{0.10}=0.60 \\]

Therefore, 60% of failed documents are scanned PDFs.

Notice the distinction:

- Probability of failure given that a document is scanned: 30%.
- Probability that a document is scanned given that processing failed: 60%.

These are different conditional probabilities.

## **39.12 Interactive Bayes' theorem calculator**

Suppose your company has an AI system that flags potentially defective documents.

### **Bayesian classification simulator**

Assume 10,000 documents are evaluated.

Actual defective documents

**5%**

True positive rate

**95%**

False positive rate

**5%**

Expected true positives

# **475**

Expected false positives

# **475**

Probability that a flagged document is actually defective

# **50.00%**

True positives

False positives

Even a classifier with high sensitivity can produce many false alarms when the condition being detected is rare.

This is known as the importance of the **base rate** in probability and classification.

# **Part E: Probability Distributions**

## **39.13 What is a probability distribution?**

A probability distribution describes the possible values of a random variable and their corresponding probabilities.

| Distribution | Suitable for                                        | Example                                      |
| ------------ | --------------------------------------------------- | -------------------------------------------- |
| Bernoulli    | Single binary event                                 | LLM request succeeds or fails                |
| Binomial     | Number of successes in fixed trials                 | Successful extractions among 100 documents   |
| Poisson      | Event counts over an interval                       | Incoming requests per minute                 |
| Normal       | Approximately symmetric continuous measurements     | Certain measurement errors                   |
| Uniform      | Equally likely values within an interval            | Randomized retry delay                       |
| Exponential  | Time between events in a Poisson process            | Request interarrival times                   |
| Lognormal    | Positive, right-skewed measurements                 | Some transaction values and processing times |
| Student's t  | Inference involving an estimated standard deviation | Comparing sample means                       |

## **39.14 Bernoulli distribution**

A Bernoulli random variable has two possible outcomes.

```
Success = 1
Failure = 0
```

If extraction succeeds with probability 0.95:

\\[ P(X=1)=0.95 \\]

\\[ P(X=0)=0.05 \\]

Expected value:

\\[ E[X]=p \\]

Variance:

\\[ Var(X)=p(1-p) \\]

## **39.15 Binomial distribution**

The binomial distribution models the number of successes in a fixed number of independent Bernoulli trials with the same success probability.

\\[ P(X=k)=\binom{n}{k}p^k(1-p)^{n-k} \\]

Suppose you process 10 documents, each independently having a 90% probability of successful extraction.

What is the probability that all 10 succeed?

\\[ P(X=10)=0.9^{10}=34.87\\% \\]

0%15%30%45%45678910

Python:

```
from scipy.stats import binom# Probability of exactly 10 successesprint(binom.pmf(10, n=10, p=0.9))# Probability of at least 8 successesprint(binom.sf(7, n=10, p=0.9))
```

The probability of at least eight successes is approximately 92.98%.

## **39.16 Poisson distribution**

The Poisson distribution models the number of events occurring within an interval, under suitable assumptions such as a constant event rate and independent increments.

\\[ P(X=k)=\frac{e^{-\lambda}\lambda^k}{k!} \\]

Suppose your application receives an average of five requests per minute.

The probability of receiving exactly seven requests in a minute is:

```
from scipy.stats import poissonprobability = poisson.pmf(7, mu=5)print(probability)
```

Expected result: approximately 10.44%.

0%5%10%15%20%0123456789101112

Potential applications include support ticket arrivals, incoming API requests and operational workload planning.

Real application traffic may arrive in bursts and violate Poisson assumptions.

## **39.17 Normal distribution**

The normal distribution is a symmetric, bell-shaped continuous distribution characterized by its mean and standard deviation.

### **The 68–95–99.7 rule**

For a normal distribution:

| Range                            | Approximate observations |
| -------------------------------- | ------------------------ |
| Within one standard deviation    | 68.27%                   |
| Within two standard deviations   | 95.45%                   |
| Within three standard deviations | 99.73%                   |

Suppose processing time is normally distributed with a mean of 10 seconds and a standard deviation of 2 seconds.

Approximately 95.45% of observations would fall between 6 and 14 seconds.

However, actual API latency often has a right-skewed distribution, so this rule should not be applied without checking the distribution.

# **Part F: Central Limit Theorem and Standard Error**

## **39.18 What is the Central Limit Theorem?**

The Central Limit Theorem (CLT) states that, under appropriate conditions, the sampling distribution of the mean approaches a normal distribution as the sample size increases.

This can happen even when the original population is not normally distributed.

#### **From a skewed population to approximately normal sample means**

Original population

Sample means — smaller samples

Sample means — larger samples

Conceptual illustration of the sampling distribution becoming more symmetric as sample size increases.

Important distinction: the CLT does not say that the original dataset becomes normally distributed.

It describes the distribution of sample means under suitable conditions, such as independent identically distributed observations with finite variance.

## **39.19 Standard deviation vs standard error**

| Standard deviation                             | Standard error                                                  |
| ---------------------------------------------- | --------------------------------------------------------------- |
| Measures variability among observations        | Measures uncertainty in an estimator                            |
| How much individual request latency varies     | How uncertain the estimated mean latency is                     |
| Does not necessarily decrease with sample size | Standard error of the mean generally decreases with sample size |

For independent observations:

\\[ SE=\frac{s}{\sqrt{n}} \\]

Suppose request latency has a sample standard deviation of 4 seconds.

| Sample size | Standard error |
| ----------- | -------------- |
| 16          | 1 second       |
| 100         | 0.4 seconds    |
| 400         | 0.2 seconds    |
| 1,600       | 0.1 seconds    |

Increasing the sample size from 100 to 400 halves the standard error.

To halve estimation uncertainty, you generally need approximately four times as many independent observations under this relationship.

# **Part G: Confidence Intervals**

## **39.20 What is a confidence interval?**

A confidence interval provides a range estimate for an unknown population parameter.

For example, suppose you evaluate 1,000 LLM requests:

| Metric                    | Value     |
| ------------------------- | --------- |
| Sample mean latency       | 5 seconds |
| Sample standard deviation | 2 seconds |
| Sample size               | 1,000     |

An approximate 95% confidence interval for the population mean is:

\\[ \bar{x}\pm1.96\frac{s}{\sqrt{n}} \\]

\\[ 5\pm1.96\frac{2}{\sqrt{1000}} \\]

Approximately:

\\[ [4.876,\ 5.124]\text{ seconds} \\]

### **What does 95% confidence actually mean?**

If we repeatedly sampled the population and constructed confidence intervals using the same valid procedure, approximately 95% of those intervals would contain the true population mean.

It does not mean that 95% of individual requests finish within this interval.

## **39.21 Interactive confidence interval calculator**

### **Confidence interval simulator**

Sample mean latency

**5.0s**

Sample standard deviation

**2.0s**

Sample size

**100**

Confidence level

90%95%99%

95% approximate confidence interval

# **4.608 – 5.392 s**

Standard error

## **0.200s**

Margin of error

## **±0.392s**

Large-sample normal approximation assuming independent observations. Increasing sample size narrows the interval; increasing confidence widens it.

## **39.22 Confidence interval for extraction accuracy**

For a binary success rate, consider the Wilson confidence interval rather than relying blindly on a simple normal approximation.

```
from scipy.stats import binomtestresult = binomtest(    k=950,    n=1000)interval = result.proportion_ci(    confidence_level=0.95,    method="wilson")print(interval.low, interval.high)
```

This estimates an uncertainty range around the observed 95% accuracy.

For correlated document observations, such as multiple pages from the same document, ordinary independent-observation intervals can underestimate uncertainty.

# **Part H: Hypothesis Testing**

## **39.23 What is hypothesis testing?**

Hypothesis testing is a statistical method for evaluating whether observed evidence is sufficiently inconsistent with a specified hypothesis.

Suppose your existing AI model has an average response time of five seconds.

You introduce a new optimization and observe an average response time of 4.5 seconds.

The question is:

**Did the optimization genuinely improve performance, or could the observed difference be explained by random variation?**

## **39.24 Null hypothesis and alternative hypothesis**

| Hypothesis                  | Meaning                          | Example                                      |
| --------------------------- | -------------------------------- | -------------------------------------------- |
| Null hypothesis — H₀        | Assumption being tested          | Optimization does not change average latency |
| Alternative hypothesis — H₁ | Competing statistical hypothesis | Optimization changes average latency         |

For a two-sided test:

\\[ H_0:\mu\_{old}=\mu\_{new} \\]

\\[ H_1:\mu\_{old}\neq\mu\_{new} \\]

For a one-sided improvement test:

\\[ H_0:\mu\_{new}\geq\mu\_{old} \\]

\\[ H_1:\mu\_{new}<\mu\_{old} \\]

The test direction should be decided before inspecting the experimental results.

## **39.25 What is the significance level?**

The significance level, represented by α, controls the probability of incorrectly rejecting a true null hypothesis under the test assumptions.

A commonly used significance level is:

\\[ \alpha=0.05 \\]

This corresponds to a 5% Type I error threshold.

Other common significance levels include 0.01 and 0.10, depending on the consequences of an incorrect decision.

## **39.26 What is a p-value?**

A p-value measures the probability, assuming the null hypothesis and statistical model are correct, of obtaining a test statistic at least as extreme as the one observed.

#### **Two-sided significance test at α = 0.05**

For a two-sided standard normal test, the rejection regions together contain 5% of the null distribution.

### **How do you interpret a p-value?**

| P-value | Significance level | Decision          |
| ------- | ------------------ | ----------------- |
| 0.001   | 0.05               | Reject H₀         |
| 0.02    | 0.05               | Reject H₀         |
| 0.08    | 0.05               | Fail to reject H₀ |
| 0.50    | 0.05               | Fail to reject H₀ |

A p-value of 0.02 does **not** mean that there is a 98% probability that your alternative hypothesis is true.

Similarly, failing to reject the null hypothesis does not prove that the null hypothesis is true.

## **39.27 Statistical significance vs practical significance**

Suppose you evaluate an optimization using one million LLM requests.

| Metric          | Existing system | Optimized system |
| --------------- | --------------- | ---------------- |
| Average latency | 5.000 seconds   | 4.990 seconds    |
| Improvement     |                 | 10 milliseconds  |
| P-value         |                 | 0.001            |

The difference may be statistically significant because of the large sample size, but the business improvement may be negligible.

Always consider statistical significance together with effect size, confidence intervals, implementation cost and business relevance.

# **Part I: Type I Error, Type II Error and Statistical Power**

## **39.28 Types of statistical errors**

|                   | H₀ is true                         | H₀ is false                         |
| ----------------- | ---------------------------------- | ----------------------------------- |
| Reject H₀         | Type I error<br>False positive (α) | Correct detection<br>Power (1 − β)  |
| Fail to reject H₀ | Correct non-rejection<br>1 − α     | Type II error<br>False negative (β) |

### **Type I error**

You conclude that a new LLM is better when no actual improvement exists.

Business consequence: unnecessary migration, engineering expenditure and deployment risk.

### **Type II error**

You fail to detect an actual improvement in the new LLM.

Business consequence: missing a valuable optimization opportunity.

## **39.29 What is statistical power?**

Statistical power is the probability that a test correctly rejects the null hypothesis when a specified alternative is true.

\\[ Power=1-\beta \\]

If the Type II error probability is 20%, statistical power is 80%.

Power generally increases with larger samples, larger true effects, lower measurement variability and, all else equal, a higher significance level.

A small, inconclusive experiment may simply lack sufficient statistical power.

## **39.30 Sample size and minimum detectable effect**

The **minimum detectable effect (MDE)** is the smallest effect that an experiment is designed to detect with specified statistical power.

Suppose a company's current website conversion rate is 10%, and management wants to detect an improvement to 11%.

Detecting this one-percentage-point improvement requires substantially more observations than detecting an improvement from 10% to 20%.

### **A/B test sample size estimator**

Current conversion rate

**10%**

Minimum detectable improvement

**2 pp**

Statistical power

80%90%

Required sample per group

# **3,841**

Total sample

# **7,682**

Approximate equal-sized independent-group calculation for a two-sided test at α = 0.05. Does not account for clustering, attrition or repeated monitoring.

# **Part J: Statistical Tests**

Choosing the correct statistical test depends on the data type, research question, independence of observations and distribution assumptions.

## **39.31 Z-test**

A Z-test uses a standard normal reference distribution under appropriate assumptions.

For testing a population mean with known population standard deviation:

\\[ Z=\frac{\bar{x}-\mu_0}{\sigma/\sqrt{n}} \\]

Z-tests are also commonly used for comparing proportions when normal-approximation conditions are satisfied.

## **39.32 Student's t-test**

A t-test is commonly used to compare means when population standard deviations are unknown.

| Test                          | Purpose                                                               |
| ----------------------------- | --------------------------------------------------------------------- |
| One-sample t-test             | Compare a sample mean with a reference value                          |
| Independent two-sample t-test | Compare means of independent groups                                   |
| Welch's t-test                | Compare independent means without assuming equal population variances |
| Paired t-test                 | Compare related measurements from the same subjects or documents      |

## **39.33 One-sample t-test**

Suppose your organization's expected document-processing time is five seconds.

You collect a sample and want to test whether its population mean differs from five seconds.

```
from scipy.stats import ttest_1samplatencies = [4.2, 4.5, 5.1, 4.7, 4.3, 4.8]result = ttest_1samp(    latencies,    popmean=5)print(result.statistic)print(result.pvalue)
```

## **39.34 Independent two-sample t-test**

Suppose two different groups of requests are routed to two LLM providers.

```
from scipy.stats import ttest_indmodel_a = [5.2, 5.1, 4.9, 5.4, 5.0]model_b = [4.2, 4.5, 4.1, 4.3, 4.4]result = ttest_ind(    model_a,    model_b,    equal_var=False)print(result.statistic)print(result.pvalue)
```

Setting `equal_var=False` performs Welch's t-test, which does not require equal population variances.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



## **39.35 Paired t-test**

This is especially relevant to your LLM benchmarking work.

Suppose you evaluate the old and new implementations on exactly the same documents.

| Document | Old latency | New latency |
| -------- | ----------- | ----------- |
| DOC1     | 5.2s        | 4.4s        |
| DOC2     | 8.0s        | 6.5s        |
| DOC3     | 3.0s        | 2.8s        |
| DOC4     | 10.0s       | 7.5s        |
| DOC5     | 6.5s        | 5.0s        |

```
from scipy.stats import ttest_relold = [5.2, 8.0, 3.0, 10.0, 6.5]new = [4.4, 6.5, 2.8, 7.5, 5.0]result = ttest_rel(old, new)print(result.statistic)print(result.pvalue)
```

A paired t-test examines the differences between related observations.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual



It accounts for document-level differences better than treating both sets of observations as unrelated samples.

The sample here is small, so it is primarily an educational example.

# **Part K: Chi-Square Test**

## **39.36 What is a chi-square test?**

A chi-square test of independence evaluates whether two categorical variables are statistically associated.

For example, does document type have an association with extraction success?

| Document type | Success | Failure |
| ------------- | ------- | ------- |
| Digital PDF   | 760     | 40      |
| Scanned PDF   | 140     | 60      |

Null hypothesis: document type and extraction status are independent.

Alternative hypothesis: document type and extraction status are associated.

The chi-square statistic is:

\\[ \chi^2=\sum\frac{(Observed-Expected)^2}{Expected} \\]

Python:

```
from scipy.stats import chi2_contingencyobserved = [    [760, 40],    [140, 60]]chi2, p_value, dof, expected = (    chi2_contingency(        observed,        correction=False    ))print("Chi-square:", chi2)print("P-value:", p_value)print("Expected frequencies:", expected)
```

Expected frequencies under independence:

| Document type | Expected success | Expected failure |
| ------------- | ---------------- | ---------------- |
| Digital PDF   | 720              | 80               |
| Scanned PDF   | 180              | 20               |

The chi-square statistic is approximately 111.11, providing very strong evidence against independence under the stated assumptions.

This does not establish that scanning itself is the sole cause of processing failures.

For small expected cell frequencies, consider an appropriate exact test such as Fisher's exact test.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.scipy.org\&sz=32)

SciPy v1.18.0 Manual+1



# **Part L: ANOVA**

## **39.37 What is ANOVA?**

ANOVA stands for **Analysis of Variance**.

One-way ANOVA tests whether multiple population means are all equal.

Suppose you want to compare average response latency across three AI models.

0s2s4s6s8sModel AModel BModel C

Null hypothesis:

\\[ H_0:\mu_A=\mu_B=\mu_C \\]

Alternative hypothesis: at least one population mean differs.

ANOVA compares variability between groups with variability within groups.

\\[ F=\frac{Mean\ Square\_{between}}{Mean\ Square\_{within}} \\]

## **39.38 ANOVA using Python**

```
from scipy.stats import f_onewaymodel_a = [5.1, 5.2, 5.3, 5.0, 5.4]model_b = [4.1, 4.3, 4.5, 4.2, 4.4]model_c = [7.0, 7.2, 7.1, 6.9, 7.3]result = f_oneway(    model_a,    model_b,    model_c)print(result.statistic)print(result.pvalue)
```

Ordinary one-way ANOVA assumes independent observations, approximately normal within-group errors and equal population variances.

A significant result tells you that at least one mean differs. It does not directly identify which groups differ.

Post-hoc tests, such as Tukey's HSD under suitable assumptions, can investigate individual group differences while controlling multiple-comparison errors.

## **39.39 Parametric vs non-parametric tests**

| Parametric test         | Non-parametric alternative |
| ----------------------- | -------------------------- |
| Independent t-test      | Mann–Whitney U             |
| Paired t-test           | Wilcoxon signed-rank test  |
| One-way ANOVA           | Kruskal–Wallis test        |
| Pearson correlation     | Spearman rank correlation  |
| Repeated-measures ANOVA | Friedman test              |

Non-parametric tests still have assumptions. They also do not necessarily test exactly the same population parameter as their parametric counterparts.

# **Part M: Which Statistical Test Should You Use?**

### **Statistical test selector**

Outcome type

Numerical — latency, revenue, expenses

Categorical — success or failure

Number of groups or conditions

Two

Three or more

Are observations matched or repeated?

Yes

No

Are relevant parametric assumptions reasonable?

Yes

No

Potential starting test

## **Welch's t-test**

This is a simplified educational selector. Confirm the precise hypothesis, measurement scale, assumptions, sample size and dependence structure before choosing a test.

# **Part N: Covariance, Correlation and Regression**

## **39.40 What is covariance?**

Covariance measures how two numerical variables vary together.

\\[ Cov(X,Y)=\frac{\sum(x_i-\bar{x})(y_i-\bar{y})}{n-1} \\]

Positive covariance indicates that the variables tend to move in the same direction.

Negative covariance indicates that they tend to move in opposite directions.

Unlike correlation, covariance is not standardized and depends on the measurement units.

## **39.41 Correlation vs regression**

| Correlation                                     | Regression                                    |
| ----------------------------------------------- | --------------------------------------------- |
| Measures association                            | Models an outcome using explanatory variables |
| Symmetric between variables                     | Distinguishes predictors and outcomes         |
| Pearson correlation ranges from −1 to +1        | Coefficients depend on variable units         |
| Does not directly provide a prediction equation | Can produce predictions                       |

## **39.42 Simple linear regression**

Linear regression models a numerical outcome using a linear relationship.

\\[ Y=\beta_0+\beta_1X+\epsilon \\]

Where:

| Symbol | Meaning                             |
| ------ | ----------------------------------- |
| Y      | Dependent or outcome variable       |
| X      | Independent or explanatory variable |
| β₀     | Intercept                           |
| β₁     | Regression coefficient              |
| ε      | Error term                          |

Suppose you investigate how document input size relates to LLM latency.

#### **Input tokens vs response latency**

Synthetic observations and an illustrative linear relationship, not measured provider performance.

## **39.43 Implement linear regression**

```
import numpy as npfrom sklearn.linear_model import LinearRegressioninput_tokens = np.array([    5000, 10000, 15000, 20000, 25000]).reshape(-1, 1)latency = np.array([    2, 3, 4, 5, 6])model = LinearRegression()model.fit(input_tokens, latency)print("Intercept:", model.intercept_)print("Coefficient:", model.coef_)prediction = model.predict([[30000]])print("Predicted latency:", prediction[0])
```

Expected result:

```
Intercept: 1.0
Coefficient: 0.0002
Predicted latency: 7.0 seconds
```

The estimated equation is:

\\[ Latency=1+0.0002\times InputTokens \\]

This example has deliberately constructed linear data. Real LLM latency is affected by considerably more variables.

## **39.44 Multiple linear regression**

Multiple regression uses several explanatory variables.

\\[ Y=\beta_0+\beta_1X_1+\beta_2X_2+\cdots+\beta_nX_n+\epsilon \\]

For LLM latency, predictors might include input tokens, output tokens, concurrent requests, model configuration and retrieval duration.

```
features = usage[    [        "input_tokens",        "output_tokens",        "concurrent_requests",        "retrieval_latency_ms"    ]]target = usage["latency_ms"]model = LinearRegression()model.fit(features, target)
```

In a real predictive project, split data into appropriate training and evaluation sets before measuring performance.

## **39.45 Regression evaluation metrics**

| Metric      | Meaning                                                       |
| ----------- | ------------------------------------------------------------- |
| MAE         | Mean Absolute Error                                           |
| MSE         | Mean Squared Error                                            |
| RMSE        | Root Mean Squared Error                                       |
| R²          | Proportion of variation explained relative to a mean baseline |
| Adjusted R² | R² adjusted for model complexity                              |
| MAPE        | Mean Absolute Percentage Error                                |

Suppose actual business revenues are ₹10L, ₹20L and ₹30L, while predicted revenues are ₹12L, ₹18L and ₹33L.

Absolute errors are ₹2L, ₹2L and ₹3L.

\\[ MAE=\frac{2+2+3}{3}=₹2.33L \\]

\\[ RMSE=\sqrt{\frac{4+4+9}{3}}=₹2.38L \\]

MAPE becomes problematic when actual values are zero or close to zero.

## **39.46 Logistic regression**

Despite its name, logistic regression is commonly used for classification.

It estimates probabilities using the sigmoid function:

\\[ P(Y=1|X)=\frac{1}{1+e^{-z}} \\]

Business applications include customer churn prediction, transaction classification, document-processing failure prediction and customer conversion prediction.

# **Part O: A/B Testing**

This is one of the most important practical statistical concepts for AI Engineers.

## **39.47 What is A/B testing?**

A/B testing is a controlled experiment comparing two versions of a feature, workflow, model or user experience.

For example, you want to determine whether a redesigned marketing call-to-action button increases conversions.

Eligible website visitors

Random assignment

**Group A — Control**

Existing design

Learn more

5,000 visitors

# **10%**

500 conversions

**Group B — Treatment**

Updated design

Start free trial

5,000 visitors

# **12%**

600 conversions

**Compare conversion rates statistically**

Measure uplift, uncertainty and business impact

This is directly applicable to evaluating the marketing website CTA concerns you previously identified.

## **39.48 A/B testing calculation**

| Metric          | Group A | Group B |
| --------------- | ------- | ------- |
| Visitors        | 5,000   | 5,000   |
| Conversions     | 500     | 600     |
| Conversion rate | 10%     | 12%     |

Absolute improvement:

\\[ 12\\%-10\\%=2\text{ percentage points} \\]

Relative improvement:

\\[ \frac{12-10}{10}\times100=20\\% \\]

But we still need to determine whether the result is statistically significant.

## **39.49 Implement a two-proportion Z-test**

```
pip install statsmodels
```

```
from statsmodels.stats.proportion import (    proportions_ztest)conversions = [500, 600]visitors = [5000, 5000]z_statistic, p_value = proportions_ztest(    conversions,    visitors)print("Z-statistic:", z_statistic)print("P-value:", p_value)
```

The expected p-value is approximately 0.0014, which is below 0.05.

Under the experiment's assumptions, this provides evidence that the conversion rates differ.

## **39.50 Interactive A/B testing dashboard**

### **A/B experiment analyzer**

Control A

Visitors: 5,000

Conversion rate: 10%

# **500**

Conversions

Treatment B

Visitors: 5,000

Conversion rate: 12%

# **600**

Conversions

Control A

**10.00%**

Treatment B

**12.00%**

Absolute difference

# **2.00 pp**

Relative uplift

# **20.00%**

Approximate p-value

# **0.0014**

95% CI for difference

## **0.77 to 3.23 pp**

Statistically significant

At α = 0.05

Evidence supports a higher conversion rate for treatment B.

Two-sided normal approximation with independent groups and fixed sample sizes. Small event counts may require exact methods. Statistical significance alone is not a deployment recommendation.

## **39.51 Common A/B testing mistakes**

| Mistake                                                    | Correct approach                                           |
| ---------------------------------------------------------- | ---------------------------------------------------------- |
| Stop the experiment as soon as p-value drops below 0.05    | Use a predefined stopping rule or valid sequential testing |
| Compare unmatched user groups                              | Randomly assign eligible users                             |
| Change several variables unintentionally                   | Clearly define the treatment                               |
| Ignore sample size                                         | Perform power analysis                                     |
| Measure dozens of metrics and select only significant ones | Predefine primary metrics and control multiplicity         |
| Compare different seasonal periods                         | Run comparable groups concurrently                         |
| Ignore repeated users                                      | Define the correct randomization unit                      |
| Focus exclusively on conversions                           | Monitor guardrail metrics such as errors and cancellations |

# **Part P: Effect Size, Bootstrap and Multiple Comparisons**

## **39.52 What is effect size?**

Effect size measures the magnitude of a difference or relationship.

| Effect-size measure             | Application                           |
| ------------------------------- | ------------------------------------- |
| Absolute mean difference        | Latency improvement in milliseconds   |
| Relative percentage improvement | Revenue or conversion growth          |
| Cohen's d                       | Standardized difference between means |
| Odds ratio                      | Binary outcome comparisons            |
| Risk ratio                      | Relative probability of an event      |
| Cramér's V                      | Categorical association               |

For independent groups, Cohen's d can be defined as:

\\[ d=\frac{\bar{x}\_1-\bar{x}\_2}{s\_{pooled}} \\]

Always consider the actual business units as well. A standardized effect size may be less understandable to management than the number of seconds or rupees saved.

## **39.53 What is bootstrapping?**

Bootstrapping estimates sampling uncertainty by repeatedly sampling from observed data with replacement.

```
Original sample
      ↓
Resample with replacement
      ↓
Calculate metric
      ↓
Repeat thousands of times
      ↓
Estimate sampling distribution
      ↓
Calculate confidence interval
```

Python example:

```
import numpy as nprng = np.random.default_rng(42)latencies = np.array([    4.1, 5.2, 4.8, 6.1, 5.0,    4.7, 7.1, 5.3, 4.9, 5.8])samples = rng.choice(    latencies,    size=(10000, len(latencies)),    replace=True)bootstrap_means = samples.mean(axis=1)lower, upper = np.percentile(    bootstrap_means,    [2.5, 97.5])print(lower, upper)
```

This implements a basic percentile bootstrap interval.

Bootstrapping is useful for metrics whose uncertainty may be difficult to derive analytically, but it does not correct an unrepresentative sample. Time-series or clustered observations require appropriate resampling methods.

## **39.54 Multiple hypothesis testing**

Suppose your AI analytics agent independently tests 100 relationships at a 5% significance level, and all null hypotheses are actually true.

The expected number of false positives is:

\\[ 100\times0.05=5 \\]

Under independence, the probability of at least one false positive is approximately:

\\[ 1-0.95^{100}=99.41\\% \\]

Common correction methods:

| Method             | Purpose                                                |
| ------------------ | ------------------------------------------------------ |
| Bonferroni         | Control family-wise error rate conservatively          |
| Holm               | Sequential family-wise error correction                |
| Benjamini–Hochberg | Control false discovery rate under suitable conditions |

For an autonomous EDA agent, this is particularly important. An agent should not perform hundreds of statistical tests and report every result with p-value below 0.05 as a confirmed business discovery.

# **Part Q: Practical Project — Statistical Evaluation of an AI Model Upgrade**

## **39.55 Business problem**

Suppose you are evaluating a new model for your judicial metadata extraction pipeline.

You evaluate both models on the same 1,000 documents.

| Outcome                     | Documents |
| --------------------------- | --------- |
| Both models correct         | 870       |
| Only existing model correct | 30        |
| Only new model correct      | 70        |
| Both models incorrect       | 30        |
| **Total**                   | **1,000** |

Existing model

# **90%**

900 correct documents

New model

# **94%**

940 correct documents

The new model improves observed accuracy by four percentage points.

Because the same documents were evaluated by both models, the observations are paired.

## **39.56 McNemar's test**

McNemar's test evaluates differences between paired binary outcomes.

It focuses on the discordant pairs:

- Documents only the existing model extracted correctly: 30.
- Documents only the new model extracted correctly: 70.

Python:

```
from statsmodels.stats.contingency_tables import (    mcnemar)table = [    [870, 30],    [70, 30]]result = mcnemar(    table,    exact=True)print("Statistic:", result.statistic)print("P-value:", result.pvalue)
```

The expected p-value is approximately 0.0000785.

This provides strong evidence of a difference in paired extraction accuracy under the test assumptions.

## **39.57 Evaluate business impact**

Assume the following additional hypothetical benchmark results.

| Metric                         | Existing model | New model |
| ------------------------------ | -------------- | --------- |
| Extraction accuracy            | 90%            | 94%       |
| Average latency                | 8s             | 6s        |
| Cost per attempted document    | ₹0.80          | ₹0.60     |
| Total cost for 1,000 documents | ₹800           | ₹600      |
| Cost per successful document   | ₹0.89          | ₹0.64     |

### **Model evaluation summary**

Accuracy improvement

# **+4 pp**

Average latency reduction

# **25%**

Inference cost reduction

# **25%**

Cost per success reduction

# **28.19%**

Correct extractions

Incorrect extractions

02505007501KExistingNew

All benchmark figures are synthetic. The statistical test evaluates accuracy, not the significance of latency or cost differences.

A production release decision should additionally examine accuracy by document type, court, language and document length; critical-field errors; citation quality; latency distributions; privacy requirements; and integration reliability.

## **39.58 Build an AI statistical analysis agent**

For your proposed AI Business Analyst project, you could expose statistical capabilities as controlled tools.

| Tool                            | Responsibility                              |
| ------------------------------- | ------------------------------------------- |
| `describe_sample`               | Calculate descriptive statistics            |
| `compare_means`                 | Execute an appropriate mean-comparison test |
| `compare_proportions`           | Compare conversion or success rates         |
| `test_categorical_association`  | Analyze categorical relationships           |
| `calculate_confidence_interval` | Estimate statistical uncertainty            |
| `calculate_effect_size`         | Measure magnitude of differences            |
| `estimate_sample_size`          | Plan experiments                            |
| `evaluate_model_upgrade`        | Compare AI model performance                |
| `generate_statistical_report`   | Summarize verified findings                 |

A structured tool result could look like this:

```
{
  "test": "McNemar",
  "sample_size": 1000,
  "baseline_accuracy": 0.90,
  "candidate_accuracy": 0.94,
  "absolute_improvement": 0.04,
  "p_value": 0.0000785,
  "significance_level": 0.05,
  "statistically_significant": true,
  "limitations": [
    "Evaluation is limited to the selected dataset",
    "Performance across individual document categories requires validation"
  ]
}
```

The LLM can interpret the result, but the statistical calculations should be performed using trusted Python libraries.

# **Part R: Important Interview Questions and Answers**

| Interview question                                         | Interview-ready answer                                                                                        |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| What is statistics?                                        | The science of collecting, analyzing and interpreting data while accounting for uncertainty.                  |
| Descriptive vs inferential statistics?                     | Descriptive summarizes observations; inferential estimates or tests population characteristics.               |
| Population vs sample?                                      | The complete group of interest versus a subset.                                                               |
| What is sampling bias?                                     | Systematic misrepresentation of the population by the sample.                                                 |
| What is conditional probability?                           | Probability of an event given another event.                                                                  |
| What is Bayes' theorem?                                    | A mathematical rule for updating probabilities using evidence.                                                |
| What is a Bernoulli distribution?                          | A distribution representing one binary outcome.                                                               |
| What is a binomial distribution?                           | Distribution of success counts in fixed independent Bernoulli trials.                                         |
| What is a Poisson distribution?                            | A probability distribution commonly modeling event counts over intervals.                                     |
| What is a normal distribution?                             | A symmetric continuous distribution characterized by mean and variance.                                       |
| What is the Central Limit Theorem?                         | Under suitable conditions, standardized sample means approach a normal distribution as sample size increases. |
| Standard deviation vs standard error?                      | Observation variability versus uncertainty in an estimator.                                                   |
| What is a confidence interval?                             | A range produced by a procedure with a specified long-run coverage probability.                               |
| What is hypothesis testing?                                | Evaluating evidence against a statistical hypothesis.                                                         |
| What is a p-value?                                         | Probability under the null of a test statistic at least as extreme as observed.                               |
| What is α?                                                 | The significance level controlling Type I error under the test assumptions.                                   |
| What is a Type I error?                                    | Rejecting a true null hypothesis.                                                                             |
| What is a Type II error?                                   | Failing to reject a false null hypothesis.                                                                    |
| What is statistical power?                                 | Probability of rejecting the null under a specified alternative.                                              |
| What is a t-test?                                          | A statistical test commonly used to compare means.                                                            |
| What is Welch's t-test?                                    | Independent mean comparison without assuming equal variances.                                                 |
| What is a paired t-test?                                   | A test comparing the mean differences between matched observations.                                           |
| What is a chi-square test?                                 | A test commonly used to evaluate categorical associations or goodness of fit.                                 |
| What is ANOVA?                                             | A method for testing equality of multiple means.                                                              |
| What is regression?                                        | Modeling an outcome using explanatory variables.                                                              |
| What is linear regression?                                 | Modeling a numerical outcome as a linear function of predictors.                                              |
| What is logistic regression?                               | A model commonly used to estimate binary outcome probabilities.                                               |
| What is effect size?                                       | A measure of the magnitude of an observed difference or relationship.                                         |
| What is A/B testing?                                       | A controlled comparison of two alternative versions.                                                          |
| What is bootstrapping?                                     | Repeated resampling with replacement to estimate sampling uncertainty.                                        |
| What is McNemar's test?                                    | A test comparing paired binary outcomes.                                                                      |
| Does statistical significance imply business significance? | No. The effect must also be practically meaningful.                                                           |

# **Part S: Scenario-Based Interview Questions**

## **Scenario 1: How would you evaluate two LLMs?**

**Suggested answer:**

I would create a representative evaluation dataset and run both models on the same inputs. I would compare extraction accuracy, groundedness, latency, cost and failure rates.

For paired binary extraction results, I could use McNemar's test. For paired numerical latency measurements, I could use a paired t-test or another suitable method.

I would also calculate confidence intervals and effect sizes, segment the results and verify that improvements satisfy business and quality requirements.

## **Scenario 2: Your model has 95% accuracy on 20 documents. Is that reliable?**

A small sample generally produces considerable estimation uncertainty.

I would calculate an appropriate confidence interval, increase the evaluation size and ensure the sample represents production document types, sources and complexity levels.

The observed 95% accuracy alone is insufficient to establish production performance.

## **Scenario 3: Management asks whether a new dashboard improved employee productivity**

I would establish a baseline, define quality-adjusted productivity metrics and compare equivalent workloads.

Where feasible, I would use randomized assignment or an appropriate experimental design. I would measure both statistical uncertainty and practical improvement while accounting for other changes that could affect productivity.

## **Scenario 4: Your A/B test produces a p-value of 0.08**

At a predefined significance level of 0.05, I would fail to reject the null hypothesis.

I would not conclude that both versions are identical. I would inspect the confidence interval, effect size, sample size and statistical power before deciding whether further experimentation is justified.

## **Scenario 5: Which statistical test would you use to compare three LLMs?**

For numerical latency measurements from independent groups, I would consider ANOVA or Welch ANOVA depending on the assumptions.

If the same documents are evaluated across all three models, I would consider repeated-measures methods.

For matched binary accuracy results, Cochran's Q could be an appropriate starting test.

## **Scenario 6: Your extraction accuracy increased, but the results were based only on digital PDFs**

I would identify sampling bias as a potential issue.

I would include scanned PDFs, HTML documents and other relevant production categories through an appropriate sampling design. I would report category-level results and calculate an overall estimate using representative weights.

## **Scenario 7: Can an LLM perform statistical analysis independently?**

An LLM can help formulate hypotheses, select analytical tools and interpret results.

However, calculations should be executed through validated statistical libraries. The application should verify assumptions, control multiple comparisons and prevent unsupported causal conclusions.

# **Part T: Relating Statistics to Your Professional Experience**

| Your project                  | Statistical application                      |
| ----------------------------- | -------------------------------------------- |
| Nemotron judicial extraction  | Extraction accuracy and confidence intervals |
| Claude model comparisons      | Paired model evaluation                      |
| OCR benchmarks                | Error rates and comparative tests            |
| Digital vs scanned PDFs       | Categorical association analysis             |
| Judicial data sampling        | Stratified sampling                          |
| Interact tabular vs narrative | Comparative quality and latency analysis     |
| LLM usage dashboard           | Distribution and percentile analysis         |
| Document chunking             | Experimental optimization                    |
| JSON repair                   | Recovery-rate estimation                     |
| Marketing website             | CTA conversion A/B testing                   |
| Billing and subscriptions     | Churn and retention analysis                 |
| OfflineLM                     | Controlled inference benchmarks              |
| AI Business Analyst           | Automated statistical investigation          |

## **Interview-ready explanation**

> I understand how to use statistical techniques to evaluate business performance and AI systems beyond simple averages.
>
> For AI model evaluation, I would use representative sampling, confidence intervals, appropriate hypothesis tests and effect-size measurements.
>
> I can implement statistical analysis using Python, NumPy, Pandas, SciPy, Statsmodels and Scikit-learn.
>
> I also understand how to evaluate prompt changes, extraction accuracy and latency optimizations through controlled experiments.
>
> When integrating AI into business analytics, I would keep statistical calculations deterministic and use LLMs for interpretation while preserving assumptions and limitations.

# **Revision Cheat Sheet**

| Requirement                             | Statistical technique       |
| --------------------------------------- | --------------------------- |
| Understand central values               | Mean and median             |
| Measure variability                     | Standard deviation          |
| Measure estimation uncertainty          | Standard error              |
| Estimate an unknown parameter           | Confidence interval         |
| Evaluate a statistical claim            | Hypothesis testing          |
| Compare independent group means         | Welch's t-test              |
| Compare matched means                   | Paired t-test               |
| Compare multiple means                  | ANOVA                       |
| Test categorical association            | Chi-square                  |
| Compare matched binary results          | McNemar's test              |
| Model numerical outcomes                | Linear regression           |
| Model binary outcomes                   | Logistic regression         |
| Compare product variants                | A/B testing                 |
| Measure magnitude of improvement        | Effect size                 |
| Estimate uncertainty through resampling | Bootstrap                   |
| Control false discoveries               | Multiple-testing correction |
| Update probabilities using evidence     | Bayes' theorem              |

Useful reference: [SciPy statistical functions documentation](https://docs.scipy.org/doc/scipy/reference/stats.html?utm_source=chatgpt.com).

The examples, experiment results and benchmarks in this lesson use synthetic data. The Python snippets have not been independently executed here. Statistical test selection and interpretation should always account for the actual experiment design and data assumptions.

# **Preparation Progress**

Overall interview preparation

# **81.25%**

39 of 48 topics completed

Phase 1: AI and Automation

**17/17**

Phase 2: Python Development

**17/17**

Phase 3: Dashboard and MIS

**5/14**

# **Next: Topic 40 — Matplotlib, Seaborn and Data Visualization**

| Upcoming concept                | What you will learn                                |
| ------------------------------- | -------------------------------------------------- |
| Data visualization fundamentals | Communicate information visually                   |
| Chart selection                 | Choose the correct chart for each business problem |
| Matplotlib architecture         | Figures, Axes and Artists                          |
| Pyplot vs object-oriented API   | Different plotting approaches                      |
| Line charts                     | Trends over time                                   |
| Bar charts                      | Category comparisons                               |
| Stacked bar charts              | Composition and comparisons                        |
| Histograms                      | Numerical distributions                            |
| Scatter plots                   | Variable relationships                             |
| Box plots                       | Distribution and outliers                          |
| Violin plots                    | Distribution density                               |
| Heatmaps                        | Correlations and matrix visualization              |
| KDE plots                       | Estimated probability density                      |
| Pair plots                      | Multivariate exploration                           |
| Subplots                        | Combine multiple visualizations                    |
| Annotations                     | Highlight important findings                       |
| Chart customization             | Legends, labels, styles and axes                   |
| Misleading visualizations       | Common chart-design mistakes                       |
| Chart exports                   | PNG, SVG and PDF                                   |
| Automated visualization         | Generate charts programmatically                   |
| AI-powered chart selection      | Choose visualizations using LLM tools              |
| Practical project               | Generate a complete business analytics report      |

**Say Next to continue with Topic 40.**
