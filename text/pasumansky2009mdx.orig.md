# Microsoft OLAP by Mosha Pasumansky

All 118 posts from Mosha Pasumansky's blog <http://sqlblog.com/blogs/mosha/>, November 2004 to December 2009, recovered from the Internet Archive's Wayback Machine. Comments are not included. Links between posts point to sections of this file; other links are as in the original and many are now dead. Images are given as links.

## Contents

### 2004

- 2004-11-04 [Comparing members in MDX](#comparing-members-in-mdx)
- 2004-11-09 [Converting Strings to Numbers in MDX or StrToValue vs. Val](#converting-strings-to-numbers-in-mdx-or-strtovalue-vs-val)
- 2004-11-09 [Comparing Levels in MDX and CONDITION vs. SCOPE in cell calculations](#comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations)
- 2004-11-13 [Typed member properties and MDX .Properties function](#typed-member-properties-and-mdx-properties-function)
- 2004-11-21 [REX - Java OLAP browser with XMLA support](#rex---java-olap-browser-with-xmla-support)
- 2004-11-27 [Analysis Services 2000 Internals](#analysis-services-2000-internals)
- 2004-12-06 [ADOMD.NET source code for querying KPIs in Ananlysis Services 2005 in ASP.NET](#adomdnet-source-code-for-querying-kpis-in-ananlysis-services-2005-in-aspnet)
- 2004-12-07 [Marrying ChartSpace and XMLA to produce cool OLAP charts for free](#marrying-chartspace-and-xmla-to-produce-cool-olap-charts-for-free)
- 2004-12-16 [Dynamic Dimension Security in Analysis Services 2000](#dynamic-dimension-security-in-analysis-services-2000)
- 2004-12-21 [Using Linear Regression MDX functions for forecasting](#using-linear-regression-mdx-functions-for-forecasting)

### 2005

- 2005-01-13 [Loading Aggregate Data with MDX Script in Analysis Services 2005](#loading-aggregate-data-with-mdx-script-in-analysis-services-2005)
- 2005-01-23 [Recursion in MDX - How deep can it go ?](#recursion-in-mdx---how-deep-can-it-go-)
- 2005-01-25 [Kerberos Authentication and Delegation in Analysis Services 2005](#kerberos-authentication-and-delegation-in-analysis-services-2005)
- 2005-01-30 [Analysis Services 2000 vs. 2005](#analysis-services-2000-vs-2005)
- 2005-01-31 [What are the popular MDX functions ?](#what-are-the-popular-mdx-functions-)
- 2005-02-04 [OLAP and GIS - Analysis Services and MapPoint](#olap-and-gis---analysis-services-and-mappoint)
- 2005-02-13 [Performance of aggregating data from lower levels in MDX](#performance-of-aggregating-data-from-lower-levels-in-mdx)
- 2005-02-16 [Understanding changes in Yukon MDX Part I](#understanding-changes-in-yukon-mdx-part-i)
- 2005-03-27 [Weigthed Aggregation in Analysis Services](#weigthed-aggregation-in-analysis-services)
- 2005-03-31 [Random sampling of MDX set using stored procedures with server ADOMD.NET](#random-sampling-of-mdx-set-using-stored-procedures-with-server-adomdnet)
- 2005-04-02 [To quote or not to quote (in expressions of MDX calculations)](#to-quote-or-not-to-quote-in-expressions-of-mdx-calculations)
- 2005-04-10 [Improvements to dimension security in Analysis Services 2005](#improvements-to-dimension-security-in-analysis-services-2005)
- 2005-06-07 [Analysis Services 2005 Brings You Automated Time Intelligence](#analysis-services-2005-brings-you-automated-time-intelligence)
- 2005-06-08 [Migration whitepaper from AS2000 to AS2005](#migration-whitepaper-from-as2000-to-as2005)
- 2005-06-09 [What is 'MDX Missing Members Mode' in Analysis Services 2005 ?](#what-is-mdx-missing-members-mode-in-analysis-services-2005-)
- 2005-06-13 [Loading data from SAP BW into Analysis Services](#loading-data-from-sap-bw-into-analysis-services)
- 2005-06-30 [How to check if cell is empty in MDX](#how-to-check-if-cell-is-empty-in-mdx)
- 2005-10-11 [MDX functions in Analysis Services 2005](#mdx-functions-in-analysis-services-2005)
- 2005-10-13 [Formatting currency values in MDX](#formatting-currency-values-in-mdx)
- 2005-11-13 [MDX for Everyone](#mdx-for-everyone)
- 2005-11-18 [Writing multiselect friendly MDX calculations](#writing-multiselect-friendly-mdx-calculations)
- 2005-12-02 [Analysis Services 2005 protocol - XMLA over TCP/IP](#analysis-services-2005-protocol---xmla-over-tcpip)
- 2005-12-06 [Performance of multiplication in MDX](#performance-of-multiplication-in-mdx)
- 2005-12-31 [Default members, MDX Scripts, Security, KPIs and Perspectives](#default-members-mdx-scripts-security-kpis-and-perspectives)

### 2006

- 2006-01-05 [Inside OLAP Engine: Cache Prefetching](#inside-olap-engine-cache-prefetching)
- 2006-01-12 [Inside OLAP Engine: SE cache sharing](#inside-olap-engine-se-cache-sharing)
- 2006-03-08 [Local cubes password protection](#local-cubes-password-protection)
- 2006-03-14 [Ranking in MDX](#ranking-in-mdx)
- 2006-04-29 [How to work with Dimension Leaves](#how-to-work-with-dimension-leaves)
- 2006-10-07 [Member Caption Translations in MDX](#member-caption-translations-in-mdx)
- 2006-10-08 [XAML based PivotTable control](#xaml-based-pivottable-control)
- 2006-10-09 [MDX: NonEmpty, Exists and evil NonEmptyCrossJoin](#mdx-nonempty-exists-and-evil-nonemptycrossjoin)
- 2006-10-11 [Querying dimensions in MDX](#querying-dimensions-in-mdx)
- 2006-10-25 [Time calculations in UDM: Parallel Period](#time-calculations-in-udm-parallel-period)
- 2006-11-01 [Slicer and axes interaction in MDX Part 1 - coordinate overwrites](#slicer-and-axes-interaction-in-mdx-part-1---coordinate-overwrites)
- 2006-11-05 [Budget Variance - A study of MDX optimizations: evaluation modes and NON_EMPTY_BEHAVIOR](#budget-variance---a-study-of-mdx-optimizations-evaluation-modes-and-non_empty_behavior)
- 2006-11-07 [Visual Totals and Distinct Count](#visual-totals-and-distinct-count)
- 2006-11-09 [What are the natural hierarchies and why they are a good thing](#what-are-the-natural-hierarchies-and-why-they-are-a-good-thing)
- 2006-11-12 [Slicer and axis interaction in MDX Part 2 - Implicit Exists](#slicer-and-axis-interaction-in-mdx-part-2---implicit-exists)
- 2006-11-17 [Performance of running sum calculations in SP2](#performance-of-running-sum-calculations-in-sp2)
- 2006-12-13 [Display Folders](#display-folders)
- 2006-12-18 [How to aggregate values as a product (multiplication) in MDX](#how-to-aggregate-values-as-a-product-multiplication-in-mdx)

### 2007

- 2007-01-13 [Multiselect friendly MDX for calculations looking at current coordinate](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate)
- 2007-01-28 [Performance of IIF function in MDX](#performance-of-iif-function-in-mdx)
- 2007-03-06 [Averages, ratios, division by zero and NON_EMPTY_BEHAVIOR](#averages-ratios-division-by-zero-and-non_empty_behavior)
- 2007-04-19 [Best practices for server ADOMD.NET stored procedures](#best-practices-for-server-adomdnet-stored-procedures)
- 2007-05-23 [How to get the today's date in MDX](#how-to-get-the-todays-date-in-mdx)
- 2007-05-23 [I need your help or how to make multiselect work seamlessly in MDX](#i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx)
- 2007-05-27 [Counting Days in MDX](#counting-days-in-mdx)
- 2007-06-01 [Counting 'in-flight' events in MDX](#counting-in-flight-events-in-mdx)
- 2007-06-02 [Notes about Notes from Microsoft BI Conference](#notes-about-notes-from-microsoft-bi-conference)
- 2007-06-07 [Katmai June CTP - Attribute Relationships tab](#katmai-june-ctp---attribute-relationships-tab)
- 2007-06-09 [MDX is like chess. Are you ready to play against Grandmaster ?](#mdx-is-like-chess-are-you-ready-to-play-against-grandmaster-)
- 2007-07-16 [BI Survey 7](#bi-survey-7)
- 2007-08-14 [MDX is like chess - Solution to the puzzle](#mdx-is-like-chess---solution-to-the-puzzle)
- 2007-08-14 [PASS Presentation "Deep Dive into MDX"](#pass-presentation-deep-dive-into-mdx)
- 2007-08-15 [AS Query Performance Hands-On-Lab during PASS](#as-query-performance-hands-on-lab-during-pass)
- 2007-08-25 [MDX in Katmai: Dynamic named sets](#mdx-in-katmai-dynamic-named-sets)
- 2007-08-26 [What is new in OLAP engine in Katmai CTP](#what-is-new-in-olap-engine-in-katmai-ctp)
- 2007-09-04 [Moving averages in MDX](#moving-averages-in-mdx)
- 2007-09-06 [Outline of the 'Deep dive to MDX' PASS presentation](#outline-of-the-deep-dive-to-mdx-pass-presentation)
- 2007-09-16 [PASS Presentation canceled :(](#pass-presentation-canceled-)
- 2007-09-18 [Announcing MDX Studio CTP1 (v0.1 Alpha)](#announcing-mdx-studio-ctp1-v01-alpha)
- 2007-09-19 [MDX Studio v0.1.1 update](#mdx-studio-v011-update)
- 2007-09-19 [MDX Studio forum](#mdx-studio-forum)
- 2007-09-26 [How to detect subselect inside MDX calculations (aka Multiselect in Excel 2007)](#how-to-detect-subselect-inside-mdx-calculations-aka-multiselect-in-excel-2007)
- 2007-11-22 [Optimizing Count(Filter(...)) expressions in MDX](#optimizing-countfilter-expressions-in-mdx)
- 2007-12-18 [MDX and partitioning](#mdx-and-partitioning)

### 2008

- 2008-03-28 [Take advantage of FE caching to optimize MDX performance](#take-advantage-of-fe-caching-to-optimize-mdx-performance)
- 2008-04-01 [Subselects, SCOPEs and hierarchy navigation MDX functions](#subselects-scopes-and-hierarchy-navigation-mdx-functions)
- 2008-06-08 [MDX answer to NextAnalytics challenge](#mdx-answer-to-nextanalytics-challenge)
- 2008-06-10 [Follow up on NextAnalytics challenge](#follow-up-on-nextanalytics-challenge)
- 2008-06-13 [BI Survey 8](#bi-survey-8)
- 2008-06-14 [Counting distinct values in MDX](#counting-distinct-values-in-mdx)
- 2008-06-16 [No OLAP Market shares for 2007](#no-olap-market-shares-for-2007)
- 2008-06-16 [MDX Formatting with MDX Studio](#mdx-formatting-with-mdx-studio)
- 2008-06-30 [Analysis Services protocol – official documentation](#analysis-services-protocol--official-documentation)
- 2008-07-01 [MDX Studio Online – Format and Parse MDX](#mdx-studio-online--format-and-parse-mdx)
- 2008-07-04 [The simpler MDX is – the better !](#the-simpler-mdx-is--the-better-)
- 2008-07-13 [Analyze MDX with MDX Studio](#analyze-mdx-with-mdx-studio)
- 2008-07-24 [Microsoft buys DATAllegro](#microsoft-buys-datallegro)
- 2008-07-29 [Product Volatility: Optimizing MDX with MDX Studio](#product-volatility-optimizing-mdx-with-mdx-studio)
- 2008-07-31 [SQL PASS Summit 2008 and MS BI Conference 2008](#sql-pass-summit-2008-and-ms-bi-conference-2008)
- 2008-08-22 [Intellisense in MDX Studio](#intellisense-in-mdx-studio)
- 2008-08-25 [Parent-Child Dimension Table Naturalizer](#parent-child-dimension-table-naturalizer)
- 2008-09-01 [Drillthrough on calculated measures](#drillthrough-on-calculated-measures)
- 2008-09-02 [Finding lowest common ancestor in set](#finding-lowest-common-ancestor-in-set)
- 2008-09-07 [Inspecting calculation dependencies with MDX Studio](#inspecting-calculation-dependencies-with-mdx-studio)
- 2008-09-11 [Ratio to “Parent on Rows” in MDX](#ratio-to-parent-on-rows-in-mdx)
- 2008-09-21 [Hierarchical trace profiling with MDX Studio](#hierarchical-trace-profiling-with-mdx-studio)
- 2008-09-25 [Mosha’s blog in other languages](#moshas-blog-in-other-languages)
- 2008-09-26 [Displaying duration values – MDX expressions in FORMAT_STRING](#displaying-duration-values--mdx-expressions-in-format_string)
- 2008-10-03 [Big announcement coming at MS BI Conference](#big-announcement-coming-at-ms-bi-conference)
- 2008-10-06 [The big news from MS BI Conference are out](#the-big-news-from-ms-bi-conference-are-out)
- 2008-10-06 [So what is exactly “Project Gemini”](#so-what-is-exactly-project-gemini)
- 2008-10-06 [Watch announcements from MS BI Conference in video recording](#watch-announcements-from-ms-bi-conference-in-video-recording)
- 2008-10-08 [MS BI Conference 2008 is over](#ms-bi-conference-2008-is-over)
- 2008-10-11 [Screencast of “MDX Studio to the rescue” presentation](#screencast-of-mdx-studio-to-the-rescue-presentation)
- 2008-10-14 [Get most out of partition slices](#get-most-out-of-partition-slices)
- 2008-10-14 [Score another point for XMLA and MDX](#score-another-point-for-xmla-and-mdx)
- 2008-10-22 [Optimizing MDX aggregation functions](#optimizing-mdx-aggregation-functions)
- 2008-10-24 [Optimizing order of sets in MDX crossjoins](#optimizing-order-of-sets-in-mdx-crossjoins)
- 2008-11-01 [Gross margin - dense vs. sparse block evaluation mode in MDX](#gross-margin---dense-vs-sparse-block-evaluation-mode-in-mdx)
- 2008-11-03 [Custom filters with MDX subcubes](#custom-filters-with-mdx-subcubes)
- 2008-11-04 [AS2008 MDX: subselects and CREATE SUBCUBE in non-visual mode](#as2008-mdx-subselects-and-create-subcube-in-non-visual-mode)
- 2008-12-31 [Deep dive to MDX presentation - slides](#deep-dive-to-mdx-presentation---slides)

### 2009

- 2009-05-14 [WolframAlpha](#wolframalpha)
- 2009-12-29 [Good Bye BI](#good-bye-bi)

---

## Comparing members in MDX

_Published 2004-11-04 10:14_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/04/comparing-members-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/04/comparing-members-in-mdx.aspx))_

Often I run across MDX expressions which require to apply different formulas based on whether or not current member is some hierarchy is equal to some particular member. For example, we may need to check whether current time member is the very first month, or whether current account is Flow. While the best way to approach those problems is try to split calculation into several calculations, each one with its own scope, it is not always possible, and the checks for member equivalence are done as part of the MDX expression itself, usually inside condition of **IIF** function. So let's see what is the best way to perform such comparisons both from correctness and performance point of view. I will use the example of check for current account being Flow. So we need to compare two members: On one hand we have MDX expression for the current account - **`[Account].CurrentMember`**, and on another hand we have unique name of the Flow account - **`[Account].&[Flow]`**. It is not uncommon to see people trying to write something like following:

```
[Account].CurrentMember = [Account].&[Flow]
```

While the above expression looks very natural, it is completely wrong ! The reason is that AS2000 implementation of operator "**=**" can only compare numbers or strings. Therefore the implicit data type conversion from member object to scalar is applied (I hope to write an article about MDX data types and type conversions soon) by converting **`[Account].CurrentMember`** to **`[Account].CurrentMember.Value`** and converting **`[Account].&[Flow]`**to **`[Account].&[Flow]`**`.Value` . So instead of comparing the member objects, this will compare their cell values ! Needless to say, that beyond the performance hit, this is also serious correctness issue, i.e. if there happen to be another account which accidentally has the same value as Flow account, the comparison will say they are equal. So realizing the problems of the above approach, people try to fix it by using property **Name** of the member, i.e.

```
[Account].CurrentMember.Name = "Flow"
```

Here, the name of the current account is compared against the string **`"Flow"`**. This is better then the previous one, but it is also not entirely correct. This expression makes an assumption, that Account hierarchy won't contain members with the same name. Analysis Services certainly allows different members in the same hierarchy to have the same name, even if they are children of the same parent. In order to fix this problem, one could improve the expression by relying on the unique names of the members through using **UniqueName** property:

```
[Account].CurrentMember.UniqueName = "[Account].&[Flow]"
```

The thinking here is that unique name is called _unique_ because it guarantees uniqueness within the whole cube, and certainly within the hierarchy. I.e. there could be no other member in the cube with unique name **`"[Account].&[Flow]"`**. Now the expression is correct, but what about performance. **UniqueName** property needs to build a string which represents unique name of the member. The algorithm for building unique name can be quite complex, because it has to guarantee uniqueness across the cube, and it involves lots of operations, such as quoting names in [ ], string concatenation, conversion of key from their native data type to strings etc. All this happens during runtime, together with final phase of string comparison between the newly built unique name of the member and string constant **`"[Account].&[Flow]"`**. This is really lots of overhead, and all of it can be avoided by using MDX operator **IS** which was designed especially for object comparisons. Using **IS** operator, the condition will become

```
[Account].CurrentMember IS [Account].&[Flow]
```

What happens now is that during parsing of this expression, engine will resolve constant member object **`[Account].&[Flow]`** to efficient internal representation (ID of that member), and then during query execution runtime, **IS** operator will simply compare ID of the account member in the current context. Therefore this approach is most efficient and correct way of comparing the members.

---

## Converting Strings to Numbers in MDX or StrToValue vs. Val

_Published 2004-11-09 10:23_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/09/converting-strings-to-numbers-in-mdx-or-strtovalue-vs-val.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/09/converting-strings-to-numbers-in-mdx-or-strtovalue-vs-val.aspx))_

In Analysis Services 2000 there often a need to convert string to number. Usually it happens when there is a level which has member property, and the values for that member property represent some number. For example, in the FoodMart 2000 sample database, the [Store Name] level of the [Store] hierarchy has member property called [Store Sqft] which represents size of the store in square feet. However, the only way in Analysis Services 2000's to access those values from MDX is by using `.Properties` function, which always returns a string regardless of the data type of the member property. It is worth to note, that internally, Analysis Services doesn't store member properties as strings, it really preserves the true data type, but unfortunately this data type is not exposed in MDX. So the user now needs to convert back this string to the number in order to perform some calculations using it. Normally one looks at MDX function list, and quickly spots the **`StrToValue`** function, which accepts string and returns number - so from the first look it seems like the perfect choice, so user writes something like

```
StrToValue([Store].CurrentMember.Properties("Store Sqft"))
```

and it also appears to work fine. However, this expression while it looks very natural has both correctness and performance problems. Let's find out what really happens here. In order to do that, we will run the following simple query:

```
WITH MEMBER Measures.x AS 'StrToValue([Store].CurrentMember.Properties("Store Sqft"))'
SELECT {x} ON 0, [Store].[Store Name].Members ON 1 FROM Sales
```

We will notice immediately, that some stores (like [Store 21], [HQ], [Store 24] etc) have #ERR against them instead of the number. What happened ? It turns out that for those stores the dimension table doesn't contain values for the store size in sqft - the column is blank. So **`[Store].CurrentMember.Properties("Store Sqft")`** returns for those stores empty string, and **`StrToValue("")`** for empty string raises an error. So it is at first puzzling, why would **`StrToValue`** return an error for empty string input, and it is even more puzzling looking into error description. Analysis Services 2000 version of the error reads

```
Formula error - syntax error - unexpected end of expression
```

And Analysis Services 2005 words it a little better:

```
An MDX expression was expected. A full statement was specified
```

It is still not clear what expression was expected, and why it had unexpected end. The answer is that `StrTo...` family of functions (i.e. `StrToValue, StrToMember, StrToSet` etc), **parse** their input strings using MDX parser, **build** an MDX expression from it and then **execute** it. I.e. they treat the input string as MDX expression itself. Therefore, all of the following is valid and work:

`StrToValue("1+1"), StrToValue("[Store].CurrentMember.Children.Count")` etc

When MDX parser is fed with empty string, it cannot reduce it to any MDX expression - hence an error is raised. (Analysis Services 2005 MDX parser actually recognizes it as a statement, albeit empty statement, which is allowed by XML/A standard, but obviously `StrToValue` cannot deal with it, since it needs an expression to execute, not a statement)

Now this explanation also highlights a performance problem of using `StrToValue` in order to convert string to member - there is relatively big overhead in parsing MDX, building execution tree, running expression evaluation etc for such a simple string as conversion of string to number. So what should be used instead ? The answer is **`Val`** function. **`Val`** function is not actually an MDX function - it is VBA function, and Analysis Services automatically make all of the applicable VBA functions part of accepted MDX. So for clarity reasons only, I will write **`VBA!Val`** instead of `Val`, but really both of them are the same. So the correct way to write the string to number conversion is

```
VBA!Val([Store].CurrentMember.Properties("Store Sqft"))
```

It is worth to remind again that in Analysis Services 2005, such constructs will be extremely rare, because the UDM model allows to truly access member properties as attributes with their native data types - but probably this would be a subject of another article...

---

## Comparing Levels in MDX and CONDITION vs. SCOPE in cell calculations

_Published 2004-11-09 13:57_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/09/comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/09/comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations.aspx))_

A follow up to the “[Comparing Members in MDX](#comparing-members-in-mdx)” blog (archived here). I just run across a [thread](http://www.sql.ru/forum/actualthread.aspx?tid=136069) on OLAP forum hosted at sql.ru, where someone makes a suggestion to exclude level from calculation by applying this formula:

```
[Products].CurrentMember.Level.Name <> "Assortiment"
```

Similar arguments as in the “[Comparing Members in MDX](#comparing-members-in-mdx)” apply here. From the correctness point of view this is almost always correct (It seems that it is unlikely to ever cause correctness problems, since level names inside hierarchy are unique, but actually it can, although in pretty corner cases. The correctness issue arises from the fact that string comparison in MDX queries is done using the client locale (or more precisely using client collation). Usually, collation in string comparison only affects the order, i.e. "less" and "greater" operators, but in some Asian languages depending on collation different characters can be considered as equal or not equal , for example with Katakana and Hiragana in Japanese).

Some people address this by using level ordinal, i.e. assuming that Assortiment level is fifth level in the hierarhcy

```
[Products].CurrentMember.Level.Ordinal <> 5
```

This will work, and won't do string operations. However cleaner and more readable solution (and with better performance) would be the use of IS operator, i.e.

```
NOT ([Products].CurrentMember.Level IS [Products].[Assortiment])
```

But actually, many times those checks should not be done in the first place. In the example from the same sql.ru thread, the comparison was used in the context of cell calculation:

```
CREATE CELL CALCULATION <cube>.<name>
```

```
FOR '([Measures].[Remainder])',
```

```
CONDITION = 'NOT ([Products].CurrentMember.Level.Name IS [Products].[Assortiment])'
```

However, in this scenario, it is better not to use condition, but instead move it inside the scope of the calculation. Assuming that Assortiment is the last level of the Products hierarchy, the cell calculation will become then

```
CREATE CELL CALCULATION <cube>.<name>
```

```
FOR '([Measures].[Remainder],
```

```
      Descendants([Products].[All Member], [Products].[Assortiment], BEFORE))'
```

The difference between the two is that in the first one, for every single cell under the scope of the cell calculation condition should be evaluated, and even when the condition is written in the most efficient way (i.e. using IS operator), it is still evaluation of MDX expression for every cell. When the level is excluded by the scope of the cell calculation, the cells are excluded in much more efficient manner by checking whether or not they are part of precomputed subcube.

.csharpcode, .csharpcode pre { font-size: small; color: black; font-family: consolas, "Courier New", courier, monospace; background-color: #ffffff; /\*white-space: pre;\*/ } .csharpcode pre { margin: 0em; } .csharpcode .rem { color: #008000; } .csharpcode .kwrd { color: #0000ff; } .csharpcode .str { color: #006080; } .csharpcode .op { color: #0000c0; } .csharpcode .preproc { color: #cc6633; } .csharpcode .asp { background-color: #ffff00; } .csharpcode .html { color: #800000; } .csharpcode .attr { color: #ff0000; } .csharpcode .alt { background-color: #f4f4f4; width: 100%; margin: 0em; } .csharpcode .lnum { color: #606060; }

---

## Typed member properties and MDX .Properties function

_Published 2004-11-13 20:43_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/13/typed-member-properties-and-mdx-properties-function.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/13/typed-member-properties-and-mdx-properties-function.aspx))_

After my previous [post](#converting-strings-to-numbers-in-mdx-or-strtovalue-vs-val) I got some questions about whether it will be possible to use **.Properties** MDX function in AS2005 in order to get true data type of the property and not the string. While it is easy to give a simple answer to this question (yes, it is possible, see details below), this question raises many other questions and interesting discussions, and I hope that one day I will cover this subject in depth. For now, I will just give a quick preview of what are the issues.

First of all, we need to look into all possible ways to access member properties:

1. **.Properties** MDX function, i.e. `[Store].CurrentMember.Properties("Store Sqft")`
2. **DIMENSION PROPERTIES** clause in the MDX **SELECT** statement, i.e.  
   `SELECT [Store].[Store Name].MEMBERS DIMENSION PROPERTIES [Store].[Store Name].[Store Sqft] ON 0`
3. **MDSCHEMA_PROPERTIES** schema rowset.
4. In ADOMD.NET, Member object has MemberProperties collection (which is implemented using one of the three methods listed above)
5. Some of the intrinsic properties can be accessed directly as MDX properties, for example **.Name**, **.UniqueName, .Level** etc.
6. In AS2005 member properties are modeled as attributes which have their own hierarchies, therefore they can be addressed in MDX as real members, i.e. `[Store].[Store Sqft].CurrentMember`

Each one of those methods may work differently with respect to data types. Depending on the context, the data type may be MDX data type, .NET data type, VARIANT data type, OLEDB data type etc. To complicate things even further, member property can have more then one data type, i.e. it has name (which is always a string), but also a key (which has its native type and type of the binding), the key can be composite (where every component could have its own data type) and AS2005 introduces yet another binding for the “value“ of member (which can have completely different data type).

So by now you hopefully appreciate the the issue here is somewhat complex, but AS2005 has nice and elegant solution, which I hope to describe in one of the future blogs.Going back to the original question of how to get **.Properties** function to return strongly typed result and not always string like in AS2K - we simply added new flag to that function. I.e.  
**`[Store].CurrentMember.Properties("Store Sqft",TYPED)`**  
does it.

---

## REX - Java OLAP browser with XMLA support

_Published 2004-11-21 20:57 · Tags: client apps_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/21/rex-java-olap-browser-with-xmla-support.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/21/rex-java-olap-browser-with-xmla-support.aspx))_

Recently, while reading postings in the [microsoft.public.sqlserver.olap](http://groups.google.com/groups?q=microsoft.public.sqlserver.olap&hl=en) newsgroup, I saw few postings from Igor Mekterovic about new free OLAP browser called REX. REX stands for waRehouse EXplorer (this is quite an unorthodox abbreviation) and it is Java application which connects to OLAP Server through XMLA. I added it to my list of products which work with Analysis Services at [http://www.mosha.com/msolap/util.htm](http://www.mosha.com/msolap/util.htm) (there are over 80 now in the list!) and when I had some time, I went to REX's web site [http://i.zpm.fer.hr/rex/](http://i.zpm.fer.hr/rex/) and downloaded it. REX is free, but is distributed as collection of .jar files - without source code. REX claims to support XMLA 1.1 and was tested against XMLA SDK, so I was really interested to get it working against Yukon, i.e. Analysis Services 2005. Unfortunatelly, I wasn't able to get it working - and I didn't debug Yukon too far to find out why. From the web page description, it appears that one of the strongest features it has - is built-in MDX editor, and REX allows to work interactively with the results of hand-written MDX queries. This feature is certainly oriented not towards end users, but towards developers, and it sounds pretty cool. Other products (such as OWC) also allow injection of MDX SELECT queries, and try to be able to work with the result, but they impose some strong restrictions on what can be done inside SELECT (for example OWC doesn't allow query calculated members, i.e. WITH clause). It would be interesting to find whether REX is less restrictive then that, certainly MDX pane plays big role in the UI screenshots. Tom Chester will probably be very happy to see this feature - he dedicated whole [article](http://www.tomchester.net/articlesdownloads/whyselect.html) to explain importance of it :) The REX's web site has few screenshots - here is more traditional one - browsing Foodmart 2000:

[Image: image](http://i.zpm.fer.hr/rex/v0.1/screen5.jpg)

---

## Analysis Services 2000 Internals

_Published 2004-11-27 12:30_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/11/27/analysis-services-2000-internals.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/11/27/analysis-services-2000-internals.aspx))_

There is a lot of resources about Microsoft Analysis Services. There are literaly hundrends of Web pages available (see [http://www.mosha.com/msolap](http://www.mosha.com/msolap)), there are dozens of books written ([http://www.mosha.com/msolap/books.htm](http://www.mosha.com/msolap/books.htm)) etc. They cover all the possible subjects about Analysis Services but one - how does the engine works internally. Such information is very scarce and difficult to find. We, as a product team, occasionally give presentations about Analysis Services internals, but the content of those presentations isn't usually publicaly available. So I was surprised to discover several presentations from TechEd 2002 on [www.only4gurus.com](http://www.only4gurus.com/), and one of them is called “[Analysis Services: Server Internals](http://www.only4gurus.com/v3/download.asp?ID=107)”. This presentation was originally prepared by my old-time friend and colleague - Sasha (Alexander) Berger together with Richard Tkachuk, and later used by Tom Conlon. To understand the context of the presentation, let's take a look at one of the first slides - supersimplified architecture of Analysis Services engine:

[Image: image](http://www.mosha.com/msolap/images/as2karch.gif)

Sasha Berger is an architect and development lead for the Storage Engine component, so naturally presentation deals with the such storage engine concepts as aggregations, on-disk record layout, indexing schemes, dimensions structure, processing, memory management, partitions, distinct count etc, but it doesn't talk about MDX, query optimizer and other aspects of Formula Engine component (the one that I am responsible for). Lastly, the relevance of this presentation to Analysis Services 2005 varies. Dimensions architecture was greatly changed in Yukon, to account for attribute based UDM, but also to enable even more scalable dimension architecture by not requiring the entire dimension to be loaded into server memory. But partitions and indexing still have a lot of in common with Analysis Services 2000, and many slides which talk about map etc would still be applicable.

---

## ADOMD.NET source code for querying KPIs in Ananlysis Services 2005 in ASP.NET

_Published 2004-12-06 19:31_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/12/06/adomd-net-source-code-for-querying-kpis-in-ananlysis-services-2005-in-asp-net.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/12/06/adomd-net-source-code-for-querying-kpis-in-ananlysis-services-2005-in-asp-net.aspx))_

One of the more publicized features of Analysis Services 2005 is the intrinsic support for the KPIs (for more information on Analysis Services 2005 check out [http://www.mosha.com/msolap/yukon.htm](http://www.mosha.com/msolap/yukon.htm)). KPIs are defined by cube designer and any client application can programmatically get the rich metadata about them (i.e. Goals, Trends, Graphics etc) and query them. Support for programmability of KPIs is built-in into all layers of Analysis Services APIs - schema rowset in XML for Analysis, OLEDB for OLAP, MDX functions, objects in ADOMD.NET object model etc. In September Olivier Pieri visited our team in Redmond for two weeks in a SWAP project, and implemented KPIViewer - an ASP.NET application for querying and displaying KPIs. Now he was kind enough to publish the essentional ADOMD.NET code for it in his [blog](http://blogs.msdn.com/olivier_pieri/archive/2004/12/06/275811.aspx). Another interesting thing about that source code is that it makes use of parametric queries in ADOMD.NET. Parametric queries are something that application developers have asked for and now Analysis Services 2005 supports them. One additional comment about Olivier's code - when he wrote it, the MDX functions KPIValue, KPIGoal, KPITrend etc didn't accept KPI name as a string, and a result he was forced to use StrToMember functions in the MDX query generation. In the more recent Yukon builds it changed, so the code now will be simplified - i.e. the following snippet

```
 myKPICommand.CommandText = @"
    SELECT { strtomember(@Value), strtomember(@Goal), strtomember(@Status), strtomember(@Trend) }
    ON COLUMNS FROM [" +myCubeDef.Name + "]";
 myKPICommand.Parameters.Clear();
 myKPICommand.Parameters.Add(new AdomdParameter("Value", "KPIValue([" + k.Name + "])"));
 myKPICommand.Parameters.Add(new AdomdParameter("Goal", "KPIGoal([" + k.Name + "])"));
 myKPICommand.Parameters.Add(new AdomdParameter("Status", "KPIStatus([" + k.Name + "])"));
 myKPICommand.Parameters.Add(new AdomdParameter("Trend", "KPITrend([" + k.Name + "])"));
```

would become

```
 myKPICommand.CommandText = @"
    SELECT { KPIValue(@Value), KPIGoal(@Goal), KPIStatus(@Status), KPITrend(@Trend) }
    ON COLUMNS FROM [" +myCubeDef.Name + "]";
 myKPICommand.Parameters.Clear();
 myKPICommand.Parameters.Add(new AdomdParameter("Value", k.Name));
 myKPICommand.Parameters.Add(new AdomdParameter("Goal",  k.Name));
 myKPICommand.Parameters.Add(new AdomdParameter("Status",k.Name));
 myKPICommand.Parameters.Add(new AdomdParameter("Trend", k.Name));
```

Finally, below is the sample screenshot of how it would look like:

[Image: image](http://www.mosha.com/msolap/images/kpiviewer.jpg)

---

## Marrying ChartSpace and XMLA to produce cool OLAP charts for free

_Published 2004-12-07 19:45 · Tags: client apps_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/12/07/marrying-chartspace-and-xmla-to-produce-cool-olap-charts-for-free.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/12/07/marrying-chartspace-and-xmla-to-produce-cool-olap-charts-for-free.aspx))_

Chris Harrington is a true beleiver in power of XML for Analysis standard (check out some of his quotes in this recent [article](http://esj.com/business_intelligence/article.aspx?EditorialsID=7377) in Enterprise Systems). He was early adopter of this technology, and he started a [blog](http://www.activeinterface.com/thinolap.html) in 2003 about all kinds of interesting things that are possible with XMLA - like [generating PowerPoint presentations from XMLA](http://www.activeinterface.com/b2003_4_12.html). Last month, Chris resurrected the blog, but unfortunatelly there is no RSS feed for it - so it is somewhat hard to keep up with the recent changes. So when I checked out what's new there today, I was blown away by the latest entry - “[FLEXpart: Flexible OLAP charting with XMLA and OWC](http://www.activeinterface.com/b2004_12_2.html)”. The idea is so simple, yet so powerful - to feed the XML from the XMLA response to the Office's ChartSpace component - to generate OLAP charts either in IE on the client or in ASP page server side. This is just such a great proof that XMLA is the right choice for the system interopbility because of its reliance on XML. Such integration between the two different components - Office Charts and Analysis Services would've been much more difficult (althouth not impossible as proved by [Richard Lees](http://www.thinslicer.com/)) without XML. Here is how the sample screenshot looks like:

[Image: image](http://www.activeinterface.com/img/flexpart-ddrk.gif)

---

## Dynamic Dimension Security in Analysis Services 2000

_Published 2004-12-16 17:05 · Tags: security_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/12/16/dynamic-dimension-security-in-analysis-services-2000.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/12/16/dynamic-dimension-security-in-analysis-services-2000.aspx))_

Subject of security in Analysis Services is close to my heart (besides my regular responsibilities, I am also responsible for the overall security in Analysis Services). According to the [OLAP Report](http://www.olapreport.com/products/MicrosoftOLAP.htm#security), Analysis Services has most advanced security features among all OLAP servers, security can be controlled on cube, dimension and cell levels, contingently and noncontingently, with or without visual totals etc. But what is even more interesting - all security definitions are done through MDX. This opens a whole big area of possibilities. For example, security definitions can be data driven, i.e. come from the member properties or even they can come from the external data sources by embedding calls to UDFs inside MDX security definitions. Another interesting scenario is to have single role behave differently for different users, by using the Username MDX function inside the security definitions. This is what we call "dynamic security". The clear advantage of this method is that instead of creating multiple roles, the single one can be maintained, which automatically adjusts as users are added, removed or their access rules change. When we released OLAP Services 7.0 SP1, I have written a [whitepaper](http://www.mosha.com/msolap/articles/datadrivencellsecurity.htm) which explained how to get both data driven and dynamic security for the cell security definitions. Later, Russ Whitney wrote two articles for SQL Server Magazine([1](http://www.windowsitpro.com/SQLServer/Article/ArticleID/27040),[2](http://www.windowsitpro.com/SQLServer/Article/ArticleID/27305)), where he explored similar ideas but applied to dimension security. Russ's articles are often cited and referred to whenever there is a need to implement data driven or dynamic dimension security. However, while those articles are technically accurate on how to configure dynamic security, they have somewhat misleading and up to incorrect statements when it comes to the number of roles that can be handled by Analysis Services. Dave Wickert has done deep and thorough investigation of the subject, and gave several presentations about it. He now offered to share his presentation slides, speaker notes, sample project, demo notes, setup instructions etc on [mosha.com](http://www.mosha.com/msolap). I am very grateful to Dave for that, and I am sure everybody who needs to implement dimension security is going to benefit greatly from his work.

- PowerPoint slides uncompressed (565 KB)  
  [http://www.mosha.com/msolap/ppt/131%20Dynamic%20Security.ppt](http://www.mosha.com/msolap/ppt/131%20Dynamic%20Security.ppt)
- ZIP archive for all of the content (516 KB)  
  [http://www.mosha.com/msolap/samples/Dynamic%20security.zip](http://www.mosha.com/msolap/samples/Dynamic%20security.zip)

Additional resources:

- Data Driven Cell Security in Microsoft OLAP Services - by Mosha Pasumansky  
  [http://www.mosha.com/msolap/articles/datadrivencellsecurity.htm](http://www.mosha.com/msolap/articles/datadrivencellsecurity.htm)
- Implementing Security in Analysis Services 2000 - presentation by Richard Tkachuk and Mosha Pasumansky in various conferences  
  [http://www.mosha.com/msolap/ppt/Implementing%20Security%20in%20Analysis%20Services%202000.ppt](http://www.mosha.com/msolap/ppt/Implementing%20Security%20in%20Analysis%20Services%202000.ppt)
- Security and Parameterization - By Russ Whitney in the SQL Magazine  
  [http://www.windowsitpro.com/SQLServer/Article/ArticleID/27040](http://www.windowsitpro.com/SQLServer/Article/ArticleID/27040)
- Customizing dimension security - by Russ Whitney  
  [http://www.windowsitpro.com/SQLServer/Article/ArticleID/27305](http://www.windowsitpro.com/SQLServer/Article/ArticleID/27305)
- Fast Track to MDX book (chapter on security)  
  [http://search.barnesandnoble.com/booksearch/isbnInquiry.asp?isbn=1852336811](http://search.barnesandnoble.com/booksearch/isbnInquiry.asp?isbn=1852336811)
- Security resources for Analysis Services on mosha.com[http://www.mosha.com/msolap/security.htm](http://www.mosha.com/msolap/security.htm)

---

## Using Linear Regression MDX functions for forecasting

_Published 2004-12-21 19:50 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2004/12/21/using-linear-regression-mdx-functions-for-forecasting.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2004/12/21/using-linear-regression-mdx-functions-for-forecasting.aspx))_

MDX provides several functions for computing linear regression, however those functions are anything but intuitive or easy to use. This is definitely an area in MDX, that given a chance I would've done differently now. The problem is that when we designed those functions, we unnecessarily generalized them so it would be possible to use them on any dimension with any expression for both "x" and "y" coordinates, but in the process of generalization, we made the most natural use cases - forecasting by Time too difficult and unnatural. Microsoft even published [KB article 307276](http://support.microsoft.com/kb/q307276/) which explains how to use MDX Linear Regressions family of functions. Unfortunately, while syntactically and mathematically the examples in this KB article are correct, they don't make sense from the business problem point of view, because instead of time, they use "Units Sales" as an "x" coordinate. So let's try to understand how those functions work and what they expect as parameters. I will be focusing on the LinRegPoint function, since it is one of the more useful functions, but same principals apply to others as well. Let's start with what Books Online tell us about it. I slightly modified the content of BOL, because it makes reference to other LinReg*xxx* functions.

[http://msdn.microsoft.com/library/default.asp?url=/library/en-us/olapdmad/agmdxfunctions_8n3o.asp](http://msdn.microsoft.com/library/default.asp?url=/library/en-us/olapdmad/agmdxfunctions_8n3o.asp)

> #### LinRegPoint
>
> Calculates the linear regression of a set and returns the value of _y_ in the regression line y = ax + b.
>
> ###### Syntax
>
> **LinRegPoint**(«Numeric Expression», «Set», «Y-Numeric Expression»[, «X-Numeric Expression»])
>
> ###### Remarks
>
> Linear regression that uses the least-squares method calculates the equation of the best-fit line for a series of points. Let the regression line be given by the following equation, where _a_ is called the slope and _b_ is called the intercept:
>
> y = ax+b
>
> **LinRegPoint** uses its last three arguments like the other **LinReg**_xxx_ functions use them: to calculate the regression line, i.e. it evaluates «Set» against the «Y-Numeric Expression» to get the set of values for the y-axis. It then evaluates «Set» against the «X-Numeric Expression», if present, to get the set of values for the x-axis. If the «X-Numeric Expression» is not present, the function uses the members of «Set» as values for the x-axis. Then, the function evaluates the first argument and uses the resulting number as the _x_ value in the regression equation (y = ax + b) to calculate the _y_ value.

Let's try to understand what this means. The idea is simple, really. In order to compute the coefficients _a_ and _b_ (also known as "slope" and "intercept" of the regression), the algorithm needs set of points - { (x<sub>1</sub> y<sub>1</sub>), (x<sub>2</sub> y<sub>2</sub>), ... (x<sub>k</sub> y<sub>k</sub>) }. LinReg*xxx* functions produce this set of points by saying that applying «Y-Numeric Expression» to the «Set» produces values for y<sub>1</sub>, y<sub>2</sub> ... y<sub>k</sub> and that applying «Y-Numeric Expression» to the «Set» produces values for x<sub>1</sub>, x<sub>2</sub> ... x<sub>k</sub>. Let's take concrete example: In the Foodmart sample database, in the cube sales, we have data for Store Sales measure in 1997, and we would like to forecast Store Sales in 1998 using linear regression. The graph for Store Sales over time in 1997 looks like following:

[Image: image](http://www.mosha.com/msolap/images/linreg1.gif)

So let's see how to model those (x,y) coordinates in MDX. The expression for y<sub>1</sub>, y<sub>2</sub> ... y<sub>k</sub> is trivial - we will just use [Measures].[Store Sales]. But what expression to use for the x<sub>1</sub>, x<sub>2</sub> ... x<sub>k</sub>? Basically, we want to put months on the axis X using following translation: 1997.Q1.January - 1, 1997.Q1.February - 2 etc. This can be achieved through various ways. One way, is to define a member property on the Month level which will do the mapping. Then the expression will become (assuming that XPosition is the name of that member property)

```
Val(Time.CurrentMember.Properties("XPosition"))
```

There is also a generic way to convert Month into its position on X axis without introducing new member properties. The MDX function Rank does exactly that - returns position of an element inside the set. So the set would be the all the months, i.e. `[Time].[Month].Members`, or making it a little bit more general - `[Time].CurrentMember.Level.Members` - this will give all the members from the current level in Time. So the «X-Numeric Expression» will look now

```
Rank([Time].CurrentMember, [Time].CurrentMember.Level.Members)
```

This is actually the most difficult part about LinReg functions - how to construct expression for the X axis. Everything else now becomes simple. Next thing that needs to be defined is «Set», i.e. over which domain the points ( x<sub>i</sub>y<sub>i</sub> ) need to computed, i.e. what would be the range of months for which we have actual Store Sales and which will be used to build linear regression's slope and intercept. It is possible to programmatically with MDX to find out the dates which had data, but this really goes outside of the scope of this article, so we will just hardcode the "training set" to be months in 1997, since this is where we have data in Foodmart's Sales cube anyway. Therefore the expression for «Set» will be

```
Descendants([Time].&[1997],[Time].CurrentMember.Level)
```

And to finish the parameters to the LinRegPoint function, we now only need to come up with the expression for the first argument. This expression is supposed to calculated X coordinates of the points which are to be forecasted - and the forecasted value y will be computed by the equation of linear regression, i.e. y = ax+b. Now, this is easy, since we already know how to compute the X coordinates, so the expression will be the same as we used for «X-Numeric Expression», i.e.

```
Rank([Time].CurrentMember, [Time].CurrentMember.Level.Members)
```

Now we simply need to put all of it together. We will define new calculated measure [Store Sales Forecast] using the following formula:

```
LinRegPoint(
  Rank(Time.CurrentMember, Time.CurrentMember.Level.MEMBERS),
  Descendants([Time].&[1997],[Time].CurrentMember.Level),
  [Measures].[Store Sales],
  Rank(Time.CurrentMember, Time.CurrentMember.Level.MEMBERS))
```

[Image: image](http://www.mosha.com/msolap/images/linregcm.JPG)

If we now will browse the cube and put [Store Sales] together with [Store Sales Forecasted] - we will see that while [Store Sales] doesn't have any data in 1998, [Store Sales Forecast] does ! However, there is a problem. The cells for ([Store Sales Forecast], [1997]) and ([Store Sales Forecast], [1998]) contain -1.#IND instead of data. The reason for that is simple - the set over which we compute linear regression uses [Time].CurrentMember.Level, so when we are looking at 1997 or 1998 - it will resolve to the Year level. And Descendants([Time].[1997], [Time].[Year]) will return a single member 1997 - indeed we only have one year with data. But, it is impossible to compute linear regression using a single point, at least two points are needed, and when only a single point is used, formula of least-square method will generate division by zero, which gets formatted as -1.#IND. Of course, it is possible to workaround this problem by testing whether we are at the year level, or whether set has a single element etc. But let's look at this problem differently. Why are we calculating forecasted sales at all levels of the Time dimension ? Shouldn't we forecast it at the lowest level only, and then let it aggregate to the higher levels ? Additional issue with the calculated measure that we created is that it hardcoded forecasting on Store Sales. What if we want to forecast on other measures - like Unit Sales, or even on calculated measures like Profit. The right solution to all those problems is to define forecasting calculation not as calculated member, but as cell calculation. Cell calculations are defined on the cells without creating new coordinate and they aggregate up by using measure aggregation function. So let's add to the Sales cube the Category dimension which conveniently have members such as "ACTUAL" and "FORECAST". Category dimension doesn't have join with fact table "sales_fact_1997", so we can create a view on top of it, adding constant field category_id which always joins to the "ACTUAL" member in the Category dimension, i.e.

```
SELECT 'ACTUAL' AS category_id, * FROM sales_fact_1997;
```

Now we will define cell calculation with the following properties:

Scope:

```
[Time].[Month].MEMBERS, {[Category].&[FORECAST]}
```

\- i.e. it applies to the Month level and to FORECAST category only

Expression:

```
LinRegPoint(
  Rank(Time.CurrentMember, Time.CurrentMember.Level.MEMBERS),
  Descendants([Time].&[1997],[Time].CurrentMember.Level),
  [Measures].[Store Sales],
  Rank(Time.CurrentMember, Time.CurrentMember.Level.MEMBERS))
```

So what happens now when we position ourselves on cell ([Store Sales], [FORECAST], [1998]) - it gets aggregated from the months in 1998, each one of which is predicted using linear regression forecasting. The result graph will look like following:

[Image: image](http://www.mosha.com/msolap/images/linreg2.gif)

---

## Loading Aggregate Data with MDX Script in Analysis Services 2005

_Published 2005-01-13 18:55 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/01/13/loading-aggregate-data-with-mdx-script-in-analysis-services-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/01/13/loading-aggregate-data-with-mdx-script-in-analysis-services-2005.aspx))_

Richard Tkachuk has just posted a new whitepaper on the [www.sqlserveranalysisservices.com](http://www.sqlserveranalysisservices.com) site called “[Loading Aggregate Data in Yukon](http://www.sqlserveranalysisservices.com/OLAPPapers/Loading%20Aggregate%20Data%20in%20AS2005v1.htm)”. It discusses several scenarios when the data is already precomputed at the non-leaf cells and needs to be loaded there instead of being aggregated from the leaves. The modeling approach Richard took is similar to what was done in Analysis Services 2000 - i.e. using parent-child hierarchies with Data Members and then using MDX to copy values from Data Members cells to the non-leaf cells. The MDX expressions themselves are simple, but what makes this whitepaper interesting, is that it demonstrates some of the new Analysis Services 2005 MDX concepts, most interesting of which is auto-recursion resolution - i.e. where Analysis Services 2000 would've raised infamous “Inifinite Recursion” error, Analysis Services 2005 knows how to resolve it. The whitepaper is conviniently labeled “v1”, which hints that this is just a first iteration. Indeed, the technique demonstrated in the current document can be futher refined and optimized, and I also think we can expect additional scenarios to be covered.

---

## Recursion in MDX - How deep can it go ?

_Published 2005-01-23 14:53 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/01/23/recursion-in-mdx-how-deep-can-it-go.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/01/23/recursion-in-mdx-how-deep-can-it-go.aspx))_

Recursive calculations are not uncommon in MDX. For example, one way to compute rolling sum over Time is to define calculated member as

```
CREATE MEMBER [Measures].[RollingSales] AS ' [Time].PrevMember + [Measures].[Sales] '
```

To understand how this expression works, it may help to rewrite it to the identical expression, but a little bit more explicitly:

```
CREATE MEMBER [Measures].[RollingSales] AS
   ' ([Time].PrevMember, [Measures].[RollingSum]) + ([Time].CurrentMember, [Measures].[Sales]) '
```

Basically, it goes to the previous time period applying the same calculation RollingSum recursively, and then adds the values of Sales for the current time period. It would be very interesting discussion to compare performance of this approach to more conventional SUM(Ytd()) - but perhaps some other time. Another example of using recursion is given in the "MDX Solutions" book, in the "Carryover of Balances for Slowly Changing Values and Reporting of Last Entered Balance" chapter. Basically there expression goes back in Time until it hits the time period which is not empty. This is classic LastNonEmpty aggregation function, which is now natively supported in Analysis Services 2005, but to since it is simple enough example which illustrates recursion, we will use it here:

```
CREATE MEMBER [Measures].[LastNonEmptyPrice] AS
   ' Iif(NOT IsEmpty([Measures].[Price], [Measures].[Price], [Time].PrevMember) '  *
```

<sup>\*</sup> ("MDX Solutions" book then goes into additional complications to account for the case when [Time].PrevMember is empty member, but this is really not needed neither in first example, nor in this one, since in that case it will evaluate to NULL member, which will automatically break recursion and return empty value).

There are more examples where recursion in MDX comes handy, but what we want here is to answer the question that George Spofford asks at page 68 of "MDX Solutions":

> We do not know whether to recommend recursive functions as general style because we do not know how deep the stack that the recursion relies on is. It seems to be deep enough for all applications that we have tried.

Analysis Services uses thread's stack for the recursive MDX function calls. Prior to AS2K SP3, there was a scalability bug, which caused about 150 KBs to be used per single recursion iteration. What it meant, that with the stack size of 4 MBs - there was space for only about 30 recursive calls. It is pure luck, that George didn't run into this limitation when he wrote a book, because if the data on which he tested was sparse enough to have 30 months in which price didn't change - the recursion calculation would've exhausted the thread stack and returned an error. In AS2KSP3 this problem was fixed, and depending on the MDX functions which are being executed, the cost of one recursion call went down to few KBs, which left room for hundreds of recursion iterations before the limit was reached. But we didn't stop there in SP3 ! What we have done, is whenever we saw that we are about to use all the stack from the current stack, we would create new thread with twice as much stack size as the current one and so on. Basically, the stack size is made virtually infinite, i.e. limited only by the amount of memory in the machine. In Analysis Services 2005 the implementation is very similar, with the difference that instead of creating new threads it creates new fibers, which are lighter and should put less load on the Windows.

Recursive calculations in MDX are cool, and often in AS2K they can outperform equivalent calculations rewritten to use loops over tuples. However, please don't consider this writeup as unconditional endorsement of recursion - just like any other tool it should be used with care and only when applicable. One of the drawbacks of recursion is that query optimizer often gives up when it sees recursion, whereas it can perform optimization when it sees iteration over set. As Analysis Services 2005 is tuning up its query optimizer - expect to see very different performance profiles from AS2K.

---

## Kerberos Authentication and Delegation in Analysis Services 2005

_Published 2005-01-25 19:14 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/01/25/kerberos-authentication-and-delegation-in-analysis-services-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/01/25/kerberos-authentication-and-delegation-in-analysis-services-2005.aspx))_

Anybody who implemented multi-tier application which needs to access Analysis Services and tried to use Windows integrated security from end to end, has run into the issue of enabling delegation, which also meant forcing Analysis Services to use Kerberos (since this is only supported SSPI provider which implements delegation). One classic example is Intranet Web app, where domain users connect with IE to ASP.NET, and ASP.NET connects to Analysis Services. This was possible to do in Analysis Services 2000 - the detailed steps are documented here: [http://www.mosha.com/msolap/articles/enablingdelegation.htm](http://www.mosha.com/msolap/articles/enablingdelegation.htm). In Analysis Services 2005, the idea is the same, but few things changed. First, Analysis Services 2005 by default will automatically choose Kerberos if it is available, unlike AS2K which defaulted to NTLM (to be more precise, AS2005 uses by default Negotiate SSPI package, which gives preference to Kerberos. It could be configured through Active Directory group policy to use only Kerberos etc). Second, Analysis Services 2005 supports multiple instances, so SPNs must reflect the instance names. It is important to note, that SPNs don't use port numbers but rather instance names in order to ensure secure mutual authentication of the named instance in case of MITM attack with hijacked redirector. Below are detailed instructions for setting up Kerberos and enabling delegation in AS2005, courtesy of Marius Dumitru who also provided the original instructions for AS2K. The permanent copy of those instructions is kept here: [http://www.mosha.com/msolap/articles/kerberos_delegation.htm](http://www.mosha.com/msolap/articles/kerberos_delegation.htm).

In order for Analysis Services 2005 to use Kerberos as an authentication protocol and enable delegation the following steps are needed:

1. The correct SPN should be registered in the Active Directory. The "setspn.exe" utility from the Windows 2000 Resource Kit can be used with the following syntax:  

   setspn.exe -A MSOLAPSvc.3/\<serverhostname>.\<domainname> \<serviceaccount>  
   and/or  
   setspn.exe -A MSOLAPSvc.3/\<serverhostname> \<serviceaccount>

   where \<serviceaccount> is either the computer name (for LocalSystem/NetworkService) or the domain account under which the server is running.
2. The user account(s) you want to be delegated must have the "Account Is Sensitive And Cannot Be Delegated" option **cleared** (i.e. **not checked**). You'll find this property in "Active Directory Users And Groups", under the "Account" property tab.
3. All computers involved must be marked as trusted for delegation (except the first and last computers in the chain).  
   For example, if a user on machine A connects to IIS on machine B which uses a COM component on machine C which uses MSOLAP90 to connect to an Analysis Services server on machine D, then the machine accounts of B and C should have the "Computer Is Trusted For Delegation" option checked (enabled) in "Active Directory Users And Computers"->"Computers"->"Computer"->"Properties".
4. If you have other servers on the chain between the user and the Analysis Services machine, and the other servers run under a service account other than "LocalSystem", then those server accounts should have the "Account Is Trusted For Delegation" option enabled in "Active Directory Users And Groups"->"User"->"Properties"->"Acount"->"Account Options".
5. All accounts (including machine accounts) must belong to the same Active Directory domain (or to trusted domains in the same forest).
6. The server (datasource) name has to be either the full DNS name of the server (fully qualified domain name, e.g. myhost.mydomain.com), or a NetBios name (myhost). Specifying a numeric IP address will disable Kerberos.

You can troubleshoot whether a server tries to use Kerberos or not by running "setspn.exe -L \<serviceaccount>" and checking whether SPNs with the following format show up in the output:

MSOLAPSvc.3/myhost.mydomain.com  
MSOLAPSvc.3/myhost

Also, the Windows Event Log will show success/failure events, but may need additional configuration to do it.

For Yukon Analysis Services named instances, the same steps apply, the only change being that the SPN formats to configure are:

MSOLAPSvc.3/\<serverhostname>.\<domainname>:\<instancename>

MSOLAPSvc.3/\<serverhostname>:\<instancename>

(i.e. the string ":instancename" gets appended to the regular SPN)

---

## Analysis Services 2000 vs. 2005

_Published 2005-01-30 23:19 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/01/30/analysis-services-2000-vs-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/01/30/analysis-services-2000-vs-2005.aspx))_

I have run across a presentation called “[Analysis Services 2000 vs. 2005](http://www.nysia.org/events/past/2004/2004129dbprof.pdf)” prepared by Jaimie Basilico and Mark Frawley (Jamie works in Microsoft as Senior Technology Specialist in the East Cost, and he is one of the best field people in Analysis Services that we have). This presentation is targeted towards people who are familiar with Analysis Services 2000 and want to come on speed with Analysis Services 2005. I have found the presentation very useful, but not all subjects are covered in the same depth. Below are my comments

- Slides 10-11: Good explanation of concept of Data Source Views (DSVs). A little bit overlap with later slides on UDM, since building cube over fact tables with different granularities is really feature of UDM, not of DSV.
- Slide 12: One-click-cube feature is great to get you started, but you still need to know your schema well
- Slide 14: Real replacement for Archive/Restore and CAB files of AS2K is built-in engine support for Backup/Restore in AS2005
- Slides 16-17: UDM overview
- Slide 18: I think mentioning of XMLA vs. non-XMLA clients and client-side caching is confusing here - especially in the context of previous bullet points. Probably the best would be to remove the last bullet point and discuss XMLA and thin-client architecture separately.
- Slides 19-29: Great overview of Proactive Caching. Definetely best part of the presentation. Worth every slide.
- Slides 30-35: KPIs, Perspectives, Actions, Translations - good overview. Wish it was more detailed, like Proactive Caching.
- Slides 36-44: Dimensions architecture. This is very important part of UDM - Role playing, Fact, Many-to-many, Reference dimensions are covered. Only one correction here - slide 39 - Fact dimensions actually don't do autoexist with other dimensions.
- Slides 45-47: MDX - this is weakest part of the presentation, changes to MDX could easily fill dozens of slides - presentation doesn't cover any of them.
- Slides 48-49: Stored procedures and server ADOMD.NET

Full presentation can be found at [http://www.nysia.org/events/past/2004/2004129dbprof.pdf](http://www.nysia.org/events/past/2004/2004129dbprof.pdf)

---

## What are the popular MDX functions ?

_Published 2005-01-31 10:55 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/01/31/what-are-the-popular-mdx-functions.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/01/31/what-are-the-popular-mdx-functions.aspx))_

There are many MDX functions. The exact number depends on how you count (are methods and properties are counted, what about operators, are polymorphic functions counted once or as many times are there are overloads, what version of the Analysis Services we are talking about etc), but around 150 is probably right. Of course, not all of them are equally useful. Some seem to pop up in almost every MDX expression (CurrentMember for example), while others are so rarely used, that nobody even know they exist (LinRegR2 anyone ?). I always wanted to find out which functions people really use, and which ones we should not have bothered to add. So I decided to mine microsoft.public.sqlserver.olap newsgroup for answers. First, I thought I would use Google Web API, and even wrote a small C# program which hooked the output of DISCOVER_FUNCTIONS schema rowset with doGoogleSearch SOAP method. However, it turned out, that doGoogleSearch doesn't work with "group:\<newsgroupname>" query term, so I had to send the search queries manually. For each MDX function I checked with Google how many different threads in microsoft.public.sqlserver.olap newsgroup was it mentioned. Note - this is not the number of times it was mentioned, but number of distinct threads. I collected results for some 108 MDX functions, but data required some more filtering/cleaninsing:

- Some of the MDX function names are also common English words, like Except, Order, Count, Lead etc. Those functions are excluded from statistics.
- Some other MDX function names are English words commonly used in OLAP terminology, like Filter, Aggregate, Sum, Members, Hierarchy etc. Those functions are excluded from statistics as well.
- Some MDX functions names are concatenation of two words for similar concepts in Analysis Services, but don't have space, like VisualTotals, DistinctCount, DefaultMember. Such functions are not excluded from statistics, because cursory look over the threads revealed that the discussion was around the functions.
- Still there were many MDX functions which also had independent meaning in English and OLAP, like Descendants, Ancestor, Head, Min, Rank etc. I decided to include them (otherwise I would only be counting functions with names like DrilldownMemberBottom - surely cannot be confused with any English word, but how useful is it). The numbers for these functions are probably overrepresented.
- The frequency of postings into newsgroup doesn't necessarily indicates how useful the function is, but also how much trouble people have with it. Best example is NonEmptyCrossJoin, which made it into Top 10. Yet I am inclined to think that this is not because everybody uses it, but because nobody understands this function. I have actually never met anybody who fully understands how NonEmptyCrossJoin works. Even I have trouble with it from time to time.

Taking into account all the if's and but's above, the results are still interesting. Some things are predictable. CurrentMember is a clear leader, as expected. IIF, Generate, CrossJoin - are all in the top 10 as well. Another expected thing is symmetric functions like PrevMember and NextMember. PrevMember was mentioned 10 times more then NextMember - and this is natural, in calculations we tend to go back in time rather then forward. In fact, I was surprised that NextMember got 17 hits at all. Same story with TopCount vs. BottomCount - who cares about worst ten, we always look at best 10, aren't we ? Well, I will put both statistics in my report though :) But Head and Tail are going head to head with almost equal ranking. Not sure why is that, given that Head and Tail are used in pretty distinct scenarios. Also, the popularity of Ancestor surprised me, somehow I didn't deal with it much, but it overtook StrToMember, PrevMember and Lag, which are thought are much more widely used. Overall, results are interesting to look at. Definitely, when choosing which MDX function to tune performance for before we ship AS2005, I am going back to this list.

Functions mentioned in more then 200 threads

| MDX Function | \# threads |
|---|---|
| CurrentMember | 3660 |
| IIF | 1340 |
| Descendants | 826 |
| Generate | 670 |
| Crossjoin | 593 |
| NonEmptyCrossJoin | 373 |
| Avg | 350 |
| Ytd | 285 |
| IsEmpty | 265 |
| TopCount | 211 |

Functions mentioned in less then 5 threads:

| MDX Function | \# threads |
|---|---|
| DrilldownMemberBottom | 0 |
| DrilldownMemberTop | 0 |
| IsSibling | 0 |
| LinRegR2 | 0 |
| LinRegVariance | 0 |
| StdevP | 0 |
| VarianceP | 0 |
| CalculationCurrentPass | 1 |
| CovarianceN | 1 |
| DrilldownLevelTop | 1 |
| DrillupMemebr | 1 |
| StddevP | 1 |
| StripCalculatedMembers | 1 |
| VarP | 1 |
| BottomSum | 2 |
| DrilldownLevelBottom | 2 |
| DrillupLevel | 2 |
| LinRegIntercect | 3 |
| TupleToStr | 3 |
| Covariance | 4 |

Full list can be found here: [http://www.mosha.com/msolap/data/MDXFunctionsPopularity.xls](http://www.mosha.com/msolap/data/MDXFunctionsPopularity.xls)

---

## OLAP and GIS - Analysis Services and MapPoint

_Published 2005-02-04 08:57 · Tags: client apps_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/02/04/olap-and-gis-analysis-services-and-mappoint.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/02/04/olap-and-gis-analysis-services-and-mappoint.aspx))_

Ever wanted to get the data from your Analysis Services cube into the geographic map. It is actually easier then you think. There is a little publicized free [OLAP AddIn for Microsoft MapPoint](http://www.microsoft.com/downloads/details.aspx?familyid=e22fe181-1d5f-4bbd-9e39-825a74fb1788&displaylang=en) which allows you to do exactly that. The way this AddIn works is it contains a wizard which builds MDX query behind the scenes, send it to the cube, and then uses standard MapPoint mechanism to map tabular resultset into the map. There are few interesting things on the way though. First wizard screen lets you to choose a measure, and the second screen asks for the geographic dimension which will map into the map.

[Image: image](http://www.mosha.com/msolap/images/mapinfow1.JPG) [Image: image](http://www.mosha.com/msolap/images/mapinfow2.JPG)

In this scenario we connect to the Foodmart 2000 database, Sales cube. Note that only hierarchy levels which have geographical information are shown - i.e. Country, State, City etc, but not other dimensions. This is done through the magic of the "Show only Geographic dimensions" checkbox. How does it do it ? I actually don't know the answer, but I like to believe that the Wizard is looking into LEVEL_TYPE column inside MDSCHEMA_LEVELS rowset. There are many different level types that can be set, and some of them are important to MDX operations (for example all Time related types are used in YTD, QTD etc; Account types are important for Account Intelligence, Currency types are important for Currentcy Conversion Wizard etc) - but there are some types which Analysis Services itself doesn't take advantage of - for example all the Geographical types. We have always said, that it is up to application to make itself more intelligent by using this kind of metadata hint, and MapPoint is great example of application which should take advantage of it.

Below is the example of how the results look like after running through wizard. I have chosen to show Store Sales by Customer City comparing sales in 1997 and 1998 in the form of sized pie charts. I.e. bigger the pie - bigger store sales were in that city. Two colors depict two different years. Anybody familiar with Foodmart's data, will notice how sales in Canada have single color - this is, of course, because Foodmart models scenario where in 1997 Foodmart was selling only in USA, but in 1998 expanded into Canada and Mexico :)

[Image: image](http://www.mosha.com/msolap/images/mapinfo.JPG)

The free OLAP AddIn for MapInfo can be downloaded from here: [http://www.microsoft.com/downloads/details.aspx?familyid=e22fe181-1d5f-4bbd-9e39-825a74fb1788&displaylang=en](http://www.microsoft.com/downloads/details.aspx?familyid=e22fe181-1d5f-4bbd-9e39-825a74fb1788&displaylang=en)

---

## Performance of aggregating data from lower levels in MDX

_Published 2005-02-13 19:34 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/02/13/performance-of-aggregating-data-from-lower-levels-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/02/13/performance-of-aggregating-data-from-lower-levels-in-mdx.aspx))_

In the "MDX Solutions" book, at pages 69-70, George Spofford discusses the task of computing expression [Units Sold] \* [Last Update of Price] at the leaf-level cells and then aggregating the result up to the higher levels. George gives the following formula to do the aggregation in MDX:

```
WITH MEMBER [Measures].[Dollars Sold] AS
'Sum (Descendants ([Time].CurrentMember, [Time].[Month]),
  Sum (Descendants ([Geography].CurrentMember, [Geography].[Store]),
   Sum (Descendants ([Products].CurrentMember, [Products].[SKU]),
    ([Measures].[Units Sold] * [Measures].[Last Update of Price])
)))'
. . .
```

This formula works, but it doesn't give the best performance. What happens in this formula is that inside one Sum function another Sum function is called as an expression etc. We end up with stack of nested Sum calls. It is better to rewrite it in a way that expresses the intention clearer:

```
WITH MEMBER [Measures].[Dollars Sold] AS
'Sum (
  Descendants ([Time].CurrentMember, [Time].[Month]) *
  Descendants ([Geography].CurrentMember, [Geography].[Store]) *
  Descendants ([Products].CurrentMember, [Products].[SKU]),
   ([Measures].[Units Sold] * [Measures].[Last Update of Price])
)'
. . .
```

I.e. we sum up directly from the right level instead descending to it step by step in every dimension. Performance will be better, because while the same number of cells will be iterated, Sum function will be called only once with simpler expression, rather then being called multiple times with complex expressions. The difference perhaps not so significant in Analysis Services 2000, but query optimizer in Analysis Services 2005 is capable of building much better query plans for the later expression.

Alternative way of achieving the same result is to use cell calculations:

```
WITH CELL CALCULATION AggDollarsSold FOR
'({[Measures].[Dollars Sold]},
  Descendants ([Time].CurrentMember, [Time].[Month]),
  Descendants ([Geography].CurrentMember, [Geography].[Store]),
  Descendants ([Products].CurrentMember, [Products].[SKU])
)'
AS ' ([Measures].[Units Sold] * [Measures].[Last Update of Price]) '
. . .
```

In this variant, we simply declare the required calculation (multiplication) at required level, and let engine aggregate from there. Again, there is not too much difference in performance between this and previous method in AS2K, but Analysis Services 2005's query optimizer can actually do pretty smart things in such scenario, because the user's intention is expressed very clearly. Actually, even syntax is much clearer in AS2005:

```
({[Measures].[Dollars Sold]},
 Descendants ([Time].CurrentMember, [Time].[Month]),
 Descendants ([Geography].CurrentMember, [Geography].[Store]),
 Descendants ([Products].CurrentMember, [Products].[SKU]))
    = [Measures].[Units Sold] * [Measures].[Last Update of Price];
```

Or, if the calculation really needs to be defined on the leaf-level of the cube, then simply

```
({[Measures].[Dollars Sold]}, Leaves()) = [Measures].[Units Sold] * [Measures].[Last Update of Price];
```

Don't you agree that this looks pretty elegant - compute the multiplication at the leaves for Dollars Sold measure and then automatically aggregate it up ! Even in AS2K the expression can be made to be more independent of metadata. Dimensions still need to be listed by names, but instead of specifying the last level in each dimension for the Descendants function, it is possible to use LEAVES flag, i.e.

```
  Descendants ([Time].CurrentMember, , LEAVES),
  Descendants ([Geography].CurrentMember, , LEAVES),
  Descendants ([Products].CurrentMember, , LEAVES)
```

In "MDX Solutions" book, [Last Update of Price] is a calculation by itself. But how would have we implemented this scenario, if [Last Update of Price] was a regular, non-calculated measure. Well, obviously the best solution would be not to do it in MDX at all, and instead load during processing by defining Dollars Sales as a measure derived from SQL row expression - [Units Sold] \* [Last Update of Price]. However this only possible if both [Units Sold] and [Last Update of Price] come from the same fact table and are at the same granularity. In Analysis Services 2005 actually there is a way to define such expressions to be done during processing even if measures are from different fact tables and at different granularities (this is done similarly to how many-to-many dimensions are done) - but this is very interesting subject by itself, and deserves dedicated article. So let's assume that for some reason we cannot perform this aggregation during processing time. Perhaps it needs to be done at granularity above the leaf-level. Or perhaps [Units Sold] and [Last Update of Price] are not measures, but instead members of Account dimension etc. Then, if there are no other calculations affecting those measures (such as custom member formulas or cell calculations), we can use the infamous NonEmptyCrossJoin function to significantly reduce the space to iterate over:

```
WITH MEMBER [Measures].[Dollars Sold] AS
'Sum (
  NonEmptyCrossJoin(
   Descendants ([Time].CurrentMember, , LEAVES),
   Descendants ([Geography].CurrentMember, , LEAVES),
   Descendants ([Products].CurrentMember, , LEAVES)
  ),
  [Measures].[Units Sold] * [Measures].[Last Update of Price]
)'
. . .
```

In Analsyis Services 2000, this last solution is probably the only practical one on non-trivial cubes. It is still not an ideal one, even if NonEmptyCrossJoin can be safely used. The reason is that since it uses Sum function directly with custom expression - the cache subsystem cannot assume that one level can be derived from another one, and will have to compute each cell separately. I.e. if user first queried all the cities in Washington, and later queried state Washington - AS2K will reaggregate all the values for the Washington from leaves instead of simply summing up the cities. Use of cell calculations would give a hint to cache subsystem that intermediate aggregates can be reused, but there is no place to inject NonEmptyCrossJoin call in there.

In Analysis Services 2005, on the other hand, the ideal solution is also the most intuitive and elegant one, that we already saw before:

```
({[Measures].[Dollars Sold]}, Leaves()) = [Measures].[Units Sold] * [Measures].[Last Update of Price];
```

Here we get best of both worlds - intermediate results can be reused just like if the data was coming from the real fact table, i.e. cache will be fully aggregatable and filterable. And query optimizer will automatically detect whether or not it is safe to automatically apply NonEmptyCrossJoin algorithm to reduce the number of cells to iterate over, and even if it is not safe to do over entire space or entire expression, it will apply it to the part of the space and part of the expression where it is safe. I.e. if we will go back to [Last Update of Price] being calculated measure, still [Units Sold] is a real measure, so query optimizer will do NonEmptyCrossJoin on it, and then perform inner join of the result with the calculated measure (since the multiplication of two numbers is NULL if either one of them NULL).

---

## Understanding changes in Yukon MDX Part I

_Published 2005-02-16 20:06 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/02/16/understanding-changes-in-yukon-mdx-part-i.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/02/16/understanding-changes-in-yukon-mdx-part-i.aspx))_

When I did a review of “[Analysis Services 2000 vs 2005](#analysis-services-2000-vs-2005)” presentation, I mentioned, that changes to MDX were not covered at all in it, and I also noted, that changes to MDX in Yukon could easily fill several presentations by themselves. And they do. In July, Rob Zare has delivered Webcast called “Understanding changes in Yukon MDX Part I”. This Webcast was mostly based on the presentation that Rob and myself prepared together for the Yukon Technical Preview. When Beta 2 shipped, this Webcast was supposed to become available, but while everybody whom I asked assures me that it is available somewhere (on Betaplace, or perhaps on Beta 2 DVD), nobody was able to point out the exact location. Since we are getting a lot of questions in the newsgroup on this subject, I decided at least to make the slides available. While this is not as good as recorded Webcast - it is still better then nothing :) Note that this is just Part I, and it was impossible to cover everything, so we had to chose what we thought would fit the “introduction“ presentation. We are working now on the “advanced“ presentation - so let me know if you want some particular content to be included there.

- MDX in UDM - cube space, autoexist, attributes vs. hierarchies, cell coordinates etc
- MDX Scripts - declarative vs. procedural, centralized calculation management etc
- Cube as a spreadsheet - Yukon calculation model
- MDX Script statements - CALCULATE, SCOPE, assignments, conditional assignments, calculation properties assignments, FREEZE etc
- Sets in WHERE clause
- MDX data types and conversion rules
- Handling of unrelated dimensions and attributes - IgnoreUnrelatedDimensions vs. ValidMeasure etc
- Automatic recursion resolution - “infinite recursion occured“ can be resolved by the engine
- Miscelaneous - aggregation over distinct count, syntax simplifications, CASE operator etc.

Slides can be downloaded from here: [http://www.mosha.com/msolap/ppt/Yukon_MDX_I.zip](http://www.mosha.com/msolap/ppt/Yukon_MDX_I.zip)  
Additional material about MDX: [http://www.mosha.com/msolap/mdx.htm](http://www.mosha.com/msolap/mdx.htm)  
Additional material about Yukon: [http://www.mosha.com/msolap/yukon.htm](http://www.mosha.com/msolap/yukon.htm)  
Additional material about Analysis Services: [http://www.mosha.com/msolap](http://www.mosha.com/msolap)

---

## Weigthed Aggregation in Analysis Services

_Published 2005-03-27 10:53_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/03/27/weigthed-aggregation-in-analysis-services.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/03/27/weigthed-aggregation-in-analysis-services.aspx))_

In the scenarios of corporate reporting it is typical to have organizational structure where child organization reports up to its parent only percentage of its value, because they are only partially owned by the parent. In Analysis Services 2000 this would be best implemented by defining the following cell calculation

```
Aggregate(Ogranization.CurrentMember.Children, Val(Ogranization.CurrentMember.Properties(”Weight”))*Measures.CurrentMember)
```

Where Weight is defined as member property of the Organization which holds the value of percentage of ownership to the parent. In Analysis Services 2005 this can be done natively. What we have done is to extend the notion of unary operators. Previously, unary operator could have been only one of the following: +, -, \*, / and \~. In Analysis Services 2005, it is possible to put inside unary operator any numeric value, which will interpreted as weight to multiple by before aggregating up. Typically this will be a number between 0 and 1, but it doesn't have to. Now, the unary operator “+” is just a private case of weight “1”, unary operator “-” private case of weight “-1”, and unary operator “\~” is private case of weight “0”. Sample database Adventure Works has example of weights as unary operators on the Organization dimension. Take a look how nice they look in UI, you don't really even need to browse unary operators binding, because UI is smart enough to automatically show the weights right next to the icon.

[Image: image](http://www.mosha.com/msolap/images/uop_weights.png)

---

## Random sampling of MDX set using stored procedures with server ADOMD.NET

_Published 2005-03-31 18:12 · Tags: stored procedure_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/03/31/random-sampling-of-mdx-set-using-stored-procedures-with-server-adomd-net.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/03/31/random-sampling-of-mdx-set-using-stored-procedures-with-server-adomd-net.aspx))_

Analysis Services 2005 comes with true server side stored procedures support. On top of that, Analysis Services 2005 also has server side ADOMD.NET object model. Server ADOMD.NET looks at first similar to client ADOMD.NET, but they serve very different purposes. Client ADOMD.NET is modeled after ADO.NET and ADOMD, and it allows sending MDX queries to the server and exposes nice object hierarchy over cube metadata. Server ADOMD.NET, on the other hand, is there to extend MDX object model itself. It operates in the same type space as MDX, for example itt has classes such as Set, Tuple, Member etc, which are very familiar to any MDX programmer. Today in the newsgroup I saw a question "How to implement random sampling from a set". This is exactly kind of task that server ADOMD.NET and stored procedures are designed for. In order to accomplish it, we will create assembly RandomSample, and implement function Sample(set, k) in it. This function has same signature as Head and Tail MDX functions, only instead of returning first or last k tuples from the set, it returns k random ones. The algorithm used here iterates over the set and probes each tuple with probability (k-j)/(n-i). I didn't prove that it produces unbiased uniform distribution, but it probably does. Anyway, the exact algorithm is not very important, what is more important is to demonstrate how to use server ADOMD.NET. After the code below is compiled into assembly, it needs to be registered in the server, and then the function Sample can be called from MDX, for example like this:

```
SELECT RandomSample.RandomSample.RandomSample.Sample(City.City.MEMBERS, 5) ON COLUMNS FROM Sales
```

The code for the stored procedure follows:

```
using Microsoft.AnalysisServices.AdomdServer;

namespace RandomSample
{
 public class RandomSample
 {
  public Set Sample(Set set, int k)
  {
   int n = set.Tuples.Count;
   if ( k >= n )
    return set;

   System.Random r = new System.Random();

   SetBuilder sb = new SetBuilder();
   int i = n;
   foreach ( Tuple t in set.Tuples )
   {
    int rnd = r.Next(i);
    if (rnd < k)
    {
     k--;
     sb.Add(t);
    }
    i--;
   }
   return sb.ToSet();
  }
 }
}
```

---

## To quote or not to quote (in expressions of MDX calculations)

_Published 2005-04-02 13:02 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/04/02/to-quote-or-not-to-quote-in-expressions-of-mdx-calculations.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/04/02/to-quote-or-not-to-quote-in-expressions-of-mdx-calculations.aspx))_

When you write MDX statements to create calculated members, named sets or cell calculations - do you use quotes around the expression or not ? Let's compare the following two statements.

```
CREATE MEMBER Sales.[Measures].[Profit] AS ' [Measures].[Sales] - [Measures].[Cost] '
```

and

```
CREATE MEMBER Sales.[Measures].[Profit] AS [Measures].[Sales] - [Measures].[Cost]
```

Which one should you use ? Everybody who had an experience with Analysis Services 2000 will immediately tell, that the first statement is correct one, and the second one will raise an error. This is indeed so in Analysis Services 2000, but let's open OLEDB for OLAP specification which is formal spec for MDX, and we will find out there, that actually the second statement is correct one, and the first one instead of defining dynamic expression Sales - Cost specifies static string, because quotes are the string delimiters ! So why there is such a discrepancy between the spec and implementation ? The reason is very prosaic. Back in January 1997 there were only 3 developers who worked on entire OLAP Services. Amir coded all the UI and DSO object model, Sasha worked on dimensions, partitions, processing and data storage, and I was working on MDX, networking, metadata and server infrastructure. Only MDX wasn't really defined back then. We had very good idea of how MDX expressions should look like, but not MDX statements. Indeed, if you can find Beta 1 version of OLEDB for OLAP, you will see that all the syntax is very different from familiar MDX's SELECTs - there was CONTEXT clause instead of FROM, FILTER clause instead of WHERE, there were no SELECT statement at all etc. So I coded the parser for MDX expressions only with the idea to extend it to the full statement syntax later. Only when the statement syntax was finalized, there were not enough time to change the parser, because it was so close to shipping of 7.0 - and as a result we just put separate statement parser on top of existing one. This of course had the drawback of requiring all the expressions to be quoted in order for the statement parser which didn't understand expressions to know their boundaries. So we shipped OLAP Services 7.0 like that. When time came for Analysis Services 2000, the schedule was tight again, there were many more important things to do - and we left things the way they were. Then came Yukon. One of the things that we really wanted to do was to bring our MDX into full compliance with OLEDB for OLAP, especially because around that time XML for Analysis specification started to take off, and it borrowed MDX syntax from OLEDB for OLAP, and obviously we wanted to be fully compliant with it. In Yukon there is single unified parser for both statements and expressions, as well as for different query dialects that Analysis Services supports such as MDX, DMX and SQL. This enabled us to fix the quote issue, and allow to support the spec defined syntax. But, of course, we couldn't break backward compatibility either. All the MDX that had been written for AS2K, must work exactly the same in AS2K5. Therefore AS2K5 supports quoted expressions as well with exactly same semantics as AS2K did. So, by now, it appears that in AS2K5 there is no difference between two forms, since both of them are supported. Actually, there is still a difference which makes the spec compliant form with no quotes to be preferable. This difference arises in error handling module. The way Yukon's MDX parser implements form with quotes, is that it treats it first as a string, and then reparses. Some location information is lost during that double step, and as a result the error messages more accurately show the location where error occured when no-quote form is used. Let's compare in Yukon. If we execute the following statement:

```
with member measures.x as 1 + kuku
select x on 0 from sales
```

We will get this nice error, which points to exact line and column inside the query where error occured

```
Query (1, 31) The dimension '[kuku]' was not found in the cube when the string, [kuku], was parsed.
```

If, however, we will use old syntax with quotes

```
with member measures.x as '1 + kuku'
select x on 0 from sales
```

The error will be the same, but less specific about the exact location:

```
The dimension '[kuku]' was not found in the cube when the string, [kuku], was parsed.
```

Conclusion is that while you don't have to rewrite all the MDX that you had for AS2K - it will work fine, for the new MDX, it is better to use the spec-compliant syntax.

---

## Improvements to dimension security in Analysis Services 2005

_Published 2005-04-10 12:30 · Tags: security_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/04/10/improvements-to-dimension-security-in-analysis-services-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/04/10/improvements-to-dimension-security-in-analysis-services-2005.aspx))_

What changed with respect to dimension security in Analysis Services 2005 ? A lot ! I will try to touch on most important changes.

**Attribute based instead of hierarchy based.**

This is perhaps the most important change. The concept of UDM goes across entire Analysis Services, and dimension security is not an exception. Just like calculations in MDX are attribute based - so is dimension security. In terms of Analysis Services 2000 it means that when master dimension is secured - all of its virtual dimensions would get secured appropriately and vice versa. For example, if we secure specific member on attribute Year - automatically all months of that year, all weeks of that year, all quarters of that year etc - get also secured. This is similar to Analysis Services 2000 - when you secure the parent - all of its children get secured, but it only worked in single hierarchy. In Analysis Services 2005 - all hierarchies: Year-Quarter-Month, Year-Week, Year-Month etc will get secured accordingly.

This magic is achieved by applying auto-exist between Allowed/Denied sets on dimension attributes. This also allows to simplify some common expression for allowed set which used to filter by member property. For example, in my book "Fast Track to MDX", we show the following example of dimension security:

```
Filter( [Store].[Store Name].MEMBERS, Val([Store].CurrentMember.Properties("Store Sqft")) < 21000)
```

In Analysis Services 2005, instead, we would simply add [Store Sqft] as additional attribute to the Store dimension, and define dimension security on it:

```
[Store].[Store Sqft].[Store Sqft].MEMBERS(0) : [Store].[Store Sqft].[Store Sqft].&[2000]
```

This will affect individual stores, and if needed other attributes such as City, State etc.

**Scalability of dimension security.**

The way dimension security was implemented in Analysis Services 2000 - was by creating special _replica_ dimension (sometimes incorrectly called "shadow" dimension. Shadow dimensions actually have nothing to do with dimension security - they are simply snapshots done during DSO transaction and dimension writeback in order to preserve ACID properties of transaction). Replica dimensions weren't the entire portion of the dimension, they only contained unsecured members (plus their siblings - as empty placeholders if siblings were secured), and the replica dimensions were created only if necessary on the fly. Still, when dimension to be secured was big (millions of members), and number of different roles was big as well (hundreds), and unsecured part was relatively big - it could've caused scalability issues, because in Analysis Services 2000 all dimensions were always loaded into memory, and this includes replicas as well. In Analysis Services 2005 the implementation is different. Dimension security is implemented as virtual bitmap on the secured attributes. This means, that in the worst case, the overhead will be - one bit per attribute member per role. In reality the picture is even better, because those bitmaps are not always implemented as pure bitmaps. For example, if there are big contiguous spaces of attribute members which are secure - they will be compressed instead of using bit per member, some important particular cases are optimized as well - like when only single member on the attribute is allowed or denied etc. But, even if those bitmaps should become very big - they can be swapped out to disk - subject of standard Analysis Services memory manager algorithm, which knows how to swap caches, metadata, dimensions etc - including security bitmaps.

**Analytical power & MDX.**

There were certain limitations on which MDX functions could be used in expressions for dimension security in Analysis Services 2000. For example, up until SP3 - UDFs weren't allowed, other MDX functions are not allowed even in SP4 - like LookupCube. None of those limitations exists in Analysis Services 2005. Using .NET stored procedures is completely seamless, there is no need to do special tricks to force registration of UDF to be included inside dimension security - all stored procedures which exist on server, database and cube are available. What is even more important, since UDFs in AS2K could only return scalar data types, the user had to produce strings and then invoke StrToSet function in order to convert them into real sets. This approach had performance implication, as well as functionality implication, since the user had to ensure that the string length doesn't exceed the allowed maximum. In AS2005, there is server ADOMD.NET object model available, which can return real MDX sets from stored procedure. Example of such stored procedure can be found [here](#random-sampling-of-mdx-set-using-stored-procedures-with-server-adomdnet).

Additionally, dimension security MDX expressions, are evaluated **after** executing MDX script of the cube - which allows them to refer to the calculated values in the cube, whereas only data at pass 0 was available in AS2K.

---

## Analysis Services 2005 Brings You Automated Time Intelligence

_Published 2005-06-07 10:19_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/06/07/analysis-services-2005-brings-you-automated-time-intelligence.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/06/07/analysis-services-2005-brings-you-automated-time-intelligence.aspx))_

Rob Zare's and mine article "[Analysis Services 2005 Brings You Automated Time Intelligence](http://www.windowsitpro.com/SQLServer/Article/ArticleID/46157/SQLServer_46157.html)" is published in the June's issue of SQL Server Magazine. However it is accessible to everyone on the Web, you don't need to have subscription (Rob and I gave up our author fees in exchange for that). What we tried to do in this article was to emphasize some of the best practices and decisions behind the design that Time Intelligence wizard does and MDX it generates. We wrote very detailed article, but unfortunatelly it was 4 (!) times bigger then what the magazine could accept, so we had to cut a lot. Also we had to make it less technical then in the beginning in order to be understood by the general reader. Nevertheless, I beleive that the result is still very interesting read. We plan to put all the material (and some more) that we were forced to cut into our upcoming book.

The article can be located here: [http://www.windowsitpro.com/SQLServer/Article/ArticleID/46157/SQLServer_46157.html](http://www.windowsitpro.com/SQLServer/Article/ArticleID/46157/SQLServer_46157.html)

---

## Migration whitepaper from AS2000 to AS2005

_Published 2005-06-08 10:35_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/06/08/migration-whitepaper-from-as2000-to-as2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/06/08/migration-whitepaper-from-as2000-to-as2005.aspx))_

There is a new whitepaper titled "[Analysis Services 2005 Migration](http://www.proclarity.com/files/whitepapers/AS2005_Migration_ProClarity.pdf)" written by Michael Young for Proclarity. It really consists of three parts. First part is an overview of Analysis Services 2005 features such as attribute hierarchies, related attributes, data source views, measure groups, perspectives etc. While first part doesn't have any information not available from elsewhere, I still recommend to read through it, because it is written well and from perspective of the user who is familiar with AS2K. The second part desctibes the Migration Wizard. It takes you step by step through the wizard and describes the decisions of the wizard and what limitations it has. Unfortunatelly this part contains several technical inaccuracies, which I would like to point out to, and hopefully they will be fixed in the updated version:

1\. It states that unary operators are not migrated. This is not correct - unary operators are fully migrated.

2\. It refers to 3 different settings w.r.t. Custom formulas:

\* Custom Rollup Formulas - says that these are not migrated

\* Custom Member Formulas - says that these are migrated as MDX expressions

\* Custom Level Formulas - says that these are migrated as assignment

In reality, there are only 2 settings:

\* Custom Rollup Formulas - migrated as an assignment inside MDX Script

\* Custom Member Formulas - migrated natively as Custom Member Formulas

3\. It mentions that roles are migrated per cube, and that the user can refine them further per measure group. This is not correct - security is always defined at the level of the cube, because this is what the end user eventually sees. There is no security per measure group.

4\. A little bit puzzling, but at the end, the paper mentions that there is a list of features which Migration Wizard won't implement. However all these features are new to Analysis Services 2005 (semiadditive measures, many-to-many dimensions etc), so of course Migration Wizard won't implement them, because these features are not to be found in AS2K cubes.

The last part of the whitepaper discusses Migration vs. Redesign questions. The list of questions is not comprehensive, but provides good start for the discussion.

So this should be useful read for people going through migration - the whitepaper is avaiable here: [http://www.proclarity.com/files/whitepapers/AS2005_Migration_ProClarity.pdf](http://www.proclarity.com/files/whitepapers/AS2005_Migration_ProClarity.pdf)

---

## What is 'MDX Missing Members Mode' in Analysis Services 2005 ?

_Published 2005-06-09 21:28 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/06/09/what-is-mdx-missing-members-mode-in-analysis-services-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/06/09/what-is-mdx-missing-members-mode-in-analysis-services-2005.aspx))_

There were many enhancements in Analysis Services 2000 to make MDX closer to SQL, both syntactically and semantically. After all, UDM is the model for both relational reporting and multidimensional analysis, and in order to support relational reporting style queries, UDM and MDX must be able to express relational semantics. One of the areas where MDX and SQL were very different was the question of how to treat missing or non-existing attribute values. Indeed, let's consider the following SQL query

```
SELECT City, SUM(Sales) FROM Sales WHERE City = 'Redmond' OR City = 'Leningrad' GROUP BY City
```

It can be translated into the following MDX query

```
SELECT {Measures.Sales} ON COLUMNS, {City.Redmond, City.Leningrad} ON ROWS FROM Sales
```

What will happen, if the dimension table has city of Redmond, but doesn't have city of Leningrad. Well, for SQL it is pretty clear what will happen - the second part of the boolean operator OR in the WHERE clause will always be false, so the resulting rowset will have single row containing total sales for Redmond. But what will happen in MDX ? In Analysis Services 2000, it will for sure raise an error - "Cannot find dimension member City.Leningrad". For reporting scenarios, especially for ad-hoc queries, where users may type in the values of the parameters, it is very important not to fail the query, but simply ignore the missing value. Another scenario where such behavior is helpful is in the client application which saves MDX query together with the view. Next time when the view is loaded, MDX query may fail, because the it may referenced members which are no longer there after cube reprocessing.

On the other hand, in SQL if the attribute (i.e. column) name is misspelled - it will result in the error. From MDX point of view, though, ROWS and COLUMNS are completely symmetrical - they are just two of the axes that can be used in SELECT. Therefore we decided that the decision whether or not unrecognized member name should raise an error should be made per dimension. Really speaking, it should've been made per attribute, or perhaps per hierarchy, but we decided that granularity on dimension was good enough. Therefore dimension has property MdxMissingMembersMode which initially could be one of the following values: Error or Ignore - which are self explanatory. The default value is Ignore, but migrated cubes would have it as Error to preseve backward compatibility. The only dimension where this property cannot be set - is Measures dimension, because it doesn't have corresponding object in AMO and engine DDL. So for measures it is always Error, which kind of makes sense.

After we released Beta 2 with this feature, we got lots of feedback. Some of it was positive, but most was negative. People were complaining that now engine silently ignores misspelled member names which makes development harder and they prefer errors. After carefully looking into each scenario, we found out, that in all of them, people didn't like this new behavior when they were authoring calculations in the MDX script or authoring dimension security or authoring KPIs etc. Again - this makes perfect sense to raise an error if member name is misspelled in the expression used in MDX script, and for dimension security it could've even been considered security hole to ignore misspellings. Imagine that you want to define dimension security by allowing access to all cities except Las Colinas. The MDX expression for denied set will look like { [City].[Las Colinas] }, but if the author makes a typo - the denied set will end up empty - which means there will be no dimension security at all. It is much safer to raise an error in this case. Therefore in the recent CTP builds, we hardcoded Mdx Missing Members Mode to always be Error when evaluating server side calculations, security, KPIs etc.

After that we discovered interesting discrepancy. The MDX Debugger is implemented by issuing same commands as in the MDX Script, but on the session. Since they are no longer cube based calculations during debugging session, the handling of Mdx Missing Members Mode changes, which means that we may produce different results during debugging from the real execution. Of course this is unacceptable, so we made the final change by adding new connection string property MdxMissingMembersMode with values Error, Ignore and Default. Normally it is set to Default, which means respect the cube dimension settings. But it can be changed - inside MDX Debugger it is overwritten to Error to match semantics of MDX Script. Also some reporting applications may choose to use Ignore in order to fully match SQL semantics regardless of the cube dimension settings.

---

## Loading data from SAP BW into Analysis Services

_Published 2005-06-13 23:07_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/06/13/loading-data-from-sap-bw-into-analysis-services.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/06/13/loading-data-from-sap-bw-into-analysis-services.aspx))_

In this [whitepaper](https://www.sdn.sap.com/irj/servlet/prt/portal/prtroot/com.sap.km.cm.docs/library/nw/dotnet/Loading%20data%20from%20SAP%20BW%20into%20Microsoft%20Analysis%20Services%20using%20Open%20Hub%20Service.pdf)Hermann Däubler he exlplains step by step how to load data from SAP BW into Analysis Services cube using SAP's Open Hub Services. To me SAP BW always looked like something very complex that I didn't even know how to approach, so I was excited to see documentation which explained exactly that. Here is the summary of the whitepaper:

_Summary  
The following paper should help to get a quick start on how into an external Microsoft Analysis Services MOLAP cube Service. Unlike using SAP .NET Connector to access one necessary to write any code. Open Hub Service is the officially unload data from SAP BW into external data targets._

The whitepaper can be found here: [https://www.sdn.sap.com/irj/servlet/prt/portal/prtroot/com.sap.km.cm.docs/library/nw/dotnet/Loading%20data%20from%20SAP%20BW%20into%20Microsoft%20Analysis%20Services%20using%20Open%20Hub%20Service.pdf](https://www.sdn.sap.com/irj/servlet/prt/portal/prtroot/com.sap.km.cm.docs/library/nw/dotnet/Loading%20data%20from%20SAP%20BW%20into%20Microsoft%20Analysis%20Services%20using%20Open%20Hub%20Service.pdf)

As an example, here are two screenshots of the hierarchy tree, first is the original hierarchy in BW and the second one - the migrated hierarchy in Analysis Manager.

[Image: image](http://www.mosha.com/msolap/images/sap_hierarchy_bw.png)[Image: image](http://www.mosha.com/msolap/images/sap_hierarchy_as.png)

---

## How to check if cell is empty in MDX

_Published 2005-06-30 23:12 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/06/30/how-to-check-if-cell-is-empty-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/06/30/how-to-check-if-cell-is-empty-in-mdx.aspx))_

Recently I was looking at cube from customer, which had hundrends of calculated members. I noticed, that many of them were simple ratios in the form of a/b. However the consultant who developed these calculated members wanted to avoid division by zero so he wrapped the expression inside IIF MDX function (on the side note, this is wide spread practice, but I really wonder whether it is worth it. If divisor is zero, then there will be no error, the cell value simply will be positive or negative infinity represented as 1.#INF - but people don't like this for some reason and prefer to replace it with NULL, which makes the user wonder why there is no data for the ratio). But what made me really surprised was how the checks for division by zero were done. It seemed like, there were no two calculated members which used the same logic. I have seem the following variants:

```
IIF(b = 0, NULL, a/b)
IIF(IsEmpty(b), NULL, a/b)
IIF(b IS NULL, NULL, a/b)
```

and all possible combinations of above, i.e.

```
IIF(b IS NULL OR IsEmpty(b), NULL, a/b)
IIF(IsEmpty(b) OR b = 0 OR b IS NULL, NULL, a/b)
```

etc. Let's try to analyze what each condition really does. The first one

```
IIF(b = 0, NULL, a/b)
```

Is actually the most correct one. The operator = compares two scalars (i.e. number or string). In the right hand side we already have number zero, so it reduces the left hand side to b.Value, i.e. value at coordinate b and compares it to zero. Since we wanted to avoid division by zero - this is all that was needed. The second expression

```
IIF(IsEmpty(b), NULL, a/b)
```

is slightly different. What it does is, it invokes MDX function IsEmpty, which, as the name suggests, checks whether cell value (in this case at coordinate b) is empty or not. Note, that if the cell value is empty, it is treated as number zero in arithmetic operations, however, it is possible, that b had value zero, which is not empty ! Therefore check for IsEmpty is appropriate when the user wants to differentiate empty or missing values from the existing values (for example in NON EMPTY like analysis), but is not appropriate for checks in division by zero. Finally the third expression

```
IIF(b IS NULL, NULL, a/b)
```

is completely absurd. If you will check my [earlier post](http://sqlblog.com/WebLog/mosha/archive/2004/11/04/4959.aspx) about IS operator, you will see that IS operator compares MDX objects, such as members or levels, but not scalars. I.e. b IS NULL will compare whether MDX member b and NULL member are the same object. Well, obviously they are not the same object, since b is existing member, and NULL member is not, therefore expression b IS NULL will always return false !

In conclusion, we established, that the correct way of checking whether expression evaluates to zero is by using = 0 syntax, and checking whether expression evaluates to empty or missing value is by using IsEmpty().

---

## MDX functions in Analysis Services 2005

_Published 2005-10-11 15:57 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/10/11/mdx-functions-in-analysis-services-2005.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/10/11/mdx-functions-in-analysis-services-2005.aspx))_

When I discuss with people new features in Analysis Services 2005, I am often asked - "So, what are the new MDX functions you introduced". I always explain, that the changes to MDX in AS2005 are huge and dramatic, but they are not in the area of MDX functions. The real story is about MDX Scripts, about attribute based calculation model which integrates into UDM vision, new language constructs and semantics etc. Of course, we have added few functions, but mostly to support other bigger features. And then I get the next question - "So how can I find out all new MDX functions you added". The good answer should have been - look in BOL, but unfortunately, BOL is not 100% correct, in a sense that it lists functions which are not implemented (e.g. Contains, InStr), lists things which aren't functions but rather statements as functions (e.g. Freeze) and doesn't list some functions which are implemented. It hurts me to say it, but if there is one single area in this product which is completely messed up - it is BOL. AS BOL is incomplete, outdated and sometimes plain wrong. Anyway, if you really want to find out all MDX functions supported, you can send MDSCHEMA_FUNCTIONS schema rowset request using either one of AS APIs - XMLA, ADOMD.NET, OLEDB, ADOMD etc and find out the full comprehensive list. So let's do it against AS2005 and check all the new functions which weren't there in AS2000.

**_New AS2005 functions_**

**Aggregate( [, ] )**

Well, this isn't new function, but there were significant changes around it. First, Aggregate works with Distinct Count measure, as well as with semiadditive measures - even when the set for Aggregate includes Time dimension. Aggregate function can also work when the current measure is calculated measure, by switching solve orders with it. I.e. If the current measure is Ratio: Sales/Cost, and we are computing Aggregate({USA, Canada}), then instead of error, it will return Aggregate({USA, Canada},Sales)/Aggregate({USA, Canada},Cost).

**.CurrentOrdinal**

This function is closely related to .Current, i.e. it can only be used with set alias while iterating over set (most commonly inside Generate). But instead of returning the tuple, it returns its current position in the set, i.e. it serves as loop counter of the Generate loop. One of the main motivations for creating this function was this interesting [thread](http://www.sql.ru/forum/actualthread.aspx?tid=154094) about implementing Pareto/ABC analysis in MDX (if you can read Russian). One simple and illustrative (although perhaps not very practical) example would be to reverse set in MDX:

```
Generate([Customer].[State Province].members as A, {A.Item(A.Count-A.CurrentOrdinal-1)})
```

**CustomData**

This function works in tandem with connection string property CustomData, and returns its value. This setup is very useful for applications which control both cube design and access methods in order to manage application users and cube security without creating Windows users. Unfortunatelly CustomData property doesn't work from OLEDB in AS2005 RTM, so use of ADOMD.NET or XMLA is required. It will be fixed for SP1, and perhaps even as RTM QFE.

**Exists( [, ] [, ])**

This function perform manually what autoexist performs automatically - i.e. it does Exists against dimension table(s). The obvious difference from the CrossJoin function (which like the rest of MDX employs autoexist) is the ability to specify filter set for Exists. There is one more variant for this function, which accepts 3 parameters instead of 2. The third parameter is the name of the measure group. In this case, Exists will be executed against fact table of that measure group instead of against dimension table(s). This variant of the function most closely resembles deprecated NonEmptyCrossJoin function.

**Existing**

OK - Existsing is technically not a function. It is an operator, like +, -, \* etc. Only it is not binary operator, it is unary operator - just like unary minus or NOT operators. So the proper way to use it is to say "Existing set". However, if parethesis are used around the set, it starts looking like a function "Existing (set)". Anyway, Existing operator is similar to the Exists function, but it uses as a filter set the current coordinate. The classic example for Existsing is to count number of customers who satisfy current slicing conditions:

```
Count(Existing Customers.[Name].Members)
```

Then, if calculated member with this expression is used in a query, which slices on USA - it will return the number of customers in USA.

**KPIGoal, KPIStatus, KPITrend, KPIValue, KPIWeight**

All those are KPI helper functions. Example of usage can be found [here](http://sqlblog.com/WebLog/mosha/archive/2004/12/06/5433.aspx) . One interesting note about these functions which is often overlooked, is that they return MDX Member object rather then numbers. I.e. it is possible to write the following query

```
SELECT {KPIValue("MyKPI"), KPIStatus("MyKPI")} on COLUMNS FROM cube
```

The curious reader will wonder what are these members that KPI functions return. Inspection of member unique name will show something like [Measures].[MyKPI Value]. These are actually hidden calculated measures which AS automatically creates behind the scenes when KPI is created. AS is smart enough to analyze the expression to check whether such measure (even if calculated) already exists, for example, if expression for the value of KPI is simply Measures.Sales - then it will be used to return from KPIValue function, and no hidden calculated measure will be created.

**KPICurrentTimeMember**

Another KPI helper function - it returns the MDX Member object, hopefully from the Time dimension. This is like customized Time's default member but the one which could be different for every KPI.

**Leaves, Root**

These two are interesting MDX functions. They are indended to be used only inside MDX Scripts to define the scope of the calculations (i.e. in the left-hand side of the assignments). Leaves function senses the current measure group, and adjusts the scope accordingly (since different measure groups can have different granularities, there is no single "cube leaves" granularity).

**MeasureGroupMeasures**

This is helper function also intended to be used inside MDX Scripts to limit the scopes to the measures from specified measure group.

**.MemberValue**

Ability to associate strongly typed numeric value with attribute members is important property of UDM. In the model definition it is done by using MemberValue binding. Let's consider an example of Product dimension, where every product has a weight. We could define Weight attribute, but how can it be used in MDX - for example in order to find all the products lighter then 5 kg. In AS2000, it would've been written like this:

```
Filter(Product.[Product Name].Members, Val(Product.CurrentMember.Properties("Weight")) < 5)
```

In AS2005 the same would be achived much simpler (and more efficient)

```
Filter(Product.[Product Name].[Product Name].Members, Product.Weight.MemberValue < 5)
```

Note, that for this to work properly it would still require Weight to be related to Product Name (either directly or indirectly), but if [Product Name] is dimension key it is always true. Another, perhaps more elegant solution is to use abovementioned Exists function, i.e.

```
Exists(Product.[Product Name].[Product Name].Members, Filter(Product.Weight.Weight.Members, Product.Weight.MemberValue < 5))
```

This approach will work correctly and efficiently regardless whether Weight and [Product Name] are related attributes or not.

**NonEmpty( [,])**

NonEmpty function gives you the power of NON EMPTY clause, but inside MDX expressions, not just at the top level of SELECT statement. It completely supercedes deprecated function NonEmptyCrossJoin, and fixes all of its shortcomings - i.e. takes into account calculations, preserve duplicates etc. The syntax is also more streamlined and similar to Exists function, i.e. NonEmpty(set, filterset).

**.UnknownMember**

Unknown members are AS mechanism to deal with RI issues in the data warehouse. For more details - read this excellent [whitepaper](http://msdn.microsoft.com/library/default.asp?url=/library/en-us/dnsql90/html/as2k5dataintegrity.asp) by T.K. Anand. .UnknownMember is somewhat similar to .DataMember, in a sense that it is another example of when MDX function is used as part of unique name for the member.

**Unorder()**

In MDX sets have always well defined order of tuples. Every MDX function which operates on the set specifies that order. Sometimes, however, order doesn't matter at all. In SQL, unless ORDER BY clause is used, the order of rows is not deterministic. Unorder(set) achives the same in MDX. It is used in order to get better performance by not spending time on proper ordering of the set. Note, that some MDX functions do it automatically, for example SUM(set) is equivalent to SUM(Unorder(set)). The best way to see this function in action, is to start AS profiler, and send SQL query to the cube. In AS2005 SQL queries are translated to MDX, and it is easy to see the MDX queries in a form of

```
SELECT NON EMPTY Unorder(L1.members*L2.members*...)
```

**_Internal functions_**

Now, there are some other MDX functions that can be seen being generated in AS Profiler. Those are internal MDX functions for internal operations, and they are not supposed to be used by anybody but AS itself. For example, during OLAP Mining Models processing, you can see ordering by function named DataId. Don't use these.

**_Bad/Deprecated functions_**

Some functions are supported by AS2005 for backward compatibility purposes, but either deprecated (which means that they could be removed in the future release) or simply bad to use. The worst offenders are listed below

**CalculationCurrentPass**

With MDX Scripts and the procedural view of execution, the cube designer doesn't need to worry anymore about passes - it is all taken care of automatically by the system. CalculationCurrentPass therefore while nominally still produces correct results, these results will be pretty much useless.

**CalculationPassValue**

Same comment as above. In general, CalculationPassValue was most commonly used in two following scenarios:

1\) Go to the previous pass, i.e. CalculationPassValue(Measures.CurrentMember, -1, RELATIVE)  
There is no need in this because of automatic recursion resolution performed by AS engine. For the practical example of such recursion resolution, see this insigtful [whitepaper](http://www.sqlserveranalysisservices.com/OLAPPapers/Loading%20Aggregate%20Data%20in%20AS2005v2.htm) by Richard Tkachuk.

2\) Go to some hardcoded pass, usually to pass 0 where no calculations exist, i.e. CalculationPassValue(Measures.CurrentMember, 0, ABSOLUTE)  
This still can be done, but FREEZE statement makes it unnessesary. Also FREEZE statement is more poweful then this.

**LinkMember**

If UDM is designed correctly, then going from one attribute to another happen due to their relationships. LinkMember, on the other hand does this linkage by comparing keys, which while can model both many to one and one to one relationships, is still only a hack. Exists function can be used for one to many and many to many relationships.

**LookupCube**

UDM vision, is that the entire model is built as a whole in single UDM. Therefore, there should be no reason to look into another cube. Like in AS2000, performance of LookupCube could be an issue, and for both these reasons it should be avoided.

**NonEmptyCrossJoin**

People who follow my blog/newsgroup postings, know that I dislike this function most. I am the one who invented near the end of AS2000, and while it solved some problems, it is very kludgy solution. I am really not proud of it. Luckily, in AS2005 there is no need for it, because most of the performance problems that it used to solve are solved natively in the engine, and for other cases there are NonEmpty and Exists functions.

**.Properties**

Use of .Properties should be avoided as much as possible. Filtering by member properties should be rewritten by using CrossJoin (or Exists). Lookups should be rewritten by using related attributes and .MemberValue. There are very few reasons to use .Properties.

**StrToMember, StrToSet etc**

String manipulations are bad. Usually they were required to do conversions from the results of UDFs, but with AS2005 supporting reach MDX object model in stored procedures (server side ADOMD.NET) this is not a reason anymore. For more details on stored procedires and MDX object model see this [blog](http://sqlblog.com/WebLog/mosha/archive/2005/03/31/9920.aspx) .

---

## Formatting currency values in MDX

_Published 2005-10-13 22:53 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/10/13/formatting-currency-values-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/10/13/formatting-currency-values-in-mdx.aspx))_

Let’s start with simple example. We have simple Sales measure and query for it with

```
SELECT Measures.Sales on COLUMNS FROM Sales
```

If this query is executed in MDX Query pane of SQL Workbench or in MDX Sample it will display the following result:

```
$266,000
```

Both of these tools, as well as most of the well-behaving AS client tools are displaying is FORMATTED_VALUE cell property of the cell. We know from OLEDB for OLAP and XMLA specifications, that FORMATTED_VALUE is derived from two other cell properties – VALUE and FORMAT_STRING by using OLE Automation VarFormat function. Let’s check these properties with the following query

```
SELECT Measures.Sales on COLUMNS FROM Sales
CELL PROPERTIES VALUE, FORMAT_STRING
```

Their respective values are 266000 and “Currency”. So applying format string “Currency” to the number 266000 yields formatted string “$266,000”.

The question that we are going to discuss in this article is how did AS decide to put $ sign in front of the number when formatting it. I.e., how did it know that Sales measure represents sales in US Dollars and not, say, in Yens, Shekels or Rubles. In order to solve this problem AS2005 extends the abovementioned specifications and introduces additional cell property called LANGUAGE. And FORMATTED_VALUE is derived using not two, but all three cell properties – VALUE, FORMAT_STRING and LANGUAGE. Let’s examine it for our example:

```
SELECT Measures.Sales on COLUMNS FROM Sales
CELL PROPERTIES VALUE, FORMAT_STRING, LANGUAGE
```

The value of LANGUAGE cell property is 1033. This is LCID for US English, and therefore the cell value is formatted as US Dollars. The exact documentation about which LCIDs produce which currency sign can be found in documentation of VarFormat function. What is more important for us now is to understand where AS gets value of LANGUAGE cell property from. There are several layers of answers to that. If you have looked at metadata model of AS2005 (either by looking at AMO or directly at AS XML DDL schema), you know that each metadata object has Language property. It can be specified explicitly on objects such as dimension or cube, and if it is not specified – it is inherited from its parent, i.e. database, and if it is not specified on database, then it is inherited from the server object. Since my server is US English, and I didn’t overwrite language property on any of the objects explicitly, all my cubes have Language 1033. If nothing else is done – MDX will use Language property of the cube to which MDX query was sent to.

So we learned how to control currency formatting per entire cube, and it works fine if all the data in the cube is in the same currency. However, it is possible, that data in the cube’s fact tables is reported in different currencies (by different subsidiaries of the company) and/or there is currency conversion set in the cube - either by using measure expressions, or by running Currency Conversion Wizard, or my using custom MDX Script calculations. Usually, either different measures are in different currencies, or, more commonly, there is (one or more) Currency dimension/attribute and each Currency member means different currency. At the extreme, every cell in the cube could be in different currency. Luckily, AS2005 allows to control it at any granularity. It is done in MDX Script, exactly the same way as other calculation properties are defined in MDX Script. Just like you can use assignments in the form

```
<subcube> = <expr>;
```

To assign values to the cells in specified subcube, and

```
BackColor(<subcube>) = <expr>;
```

To change BACK_COLOR of the cells in the specified subcube, you also can write

```
Language(<subcube>) = <expr>;
```

To set LANGUAGE of the cells in the specified subcube. Let’s run through couple of examples. If we have different currencies for different measures, we could write the following in the MDX Script:

```
Language(Measures.[Sales US])  = 1033;
Language(Measures.[Sales Yen]) = 1041;
Language(Measures.[Sales NIS]) = 1037;
Language(Measures.[Sales Rub]) = 1049;
```

In the more common scenario, when there is a Currency dimension, let’s assume that we have LCID attribute in it, which is non-aggregatable and related to the Currency Code attribute. This attribute will hold proper LCID values for different currencies. The old AS2000 way of using related attributes would’ve been to write

```
Val(Currency.[Currency Code].CurrentMember.Properties(“LCID”))
```

However, exploiting the fact that calculation model is aware of attribute relationships, the best way to write it in would be instead

```
Language(this) = Currency.LCID.MemberValue;
```

(see blog entry “[MDX Functions in AS2005](#mdx-functions-in-analysis-services-2005)” for more discussion about .MemberValue vs. .Properties). Unfortunately, Currency Conversion Wizard doesn’t have UI to select such LCID attribute, and as a result it doesn’t generate MDX Script to change the Language property, but after reading this article – you should be able to easily do it yourself.

---

## MDX for Everyone

_Published 2005-11-13 17:15_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/11/13/mdx-for-everyone.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/11/13/mdx-for-everyone.aspx))_

I was cleaning my storage room in my basement, and I noticed that that old 1.44MB diskette felt from one of the boxes. I picked it up, and I saw hand-written label across it - it read "MDX for Everyone". The wave of nostalgie overwhelmed me at this moment. I remembered, that in late 1997 I decided to write book about MDX. I even thought about cool title - "MDX for Everyone", and I did write few chapters. However, sometime in the early 1998 I have misplaced the diskette with the text, and anyway being too busy shipping OLAP Services 7.0 at that time, I forgot about it. Well, only 7 years and 3 versions later I found it again. Luckily one of my computers still had 1.44MB disk drive, and amazingly I was able to read the 7 years old disk, and my Word 2003 had no problems loading Word 97 document in it. My thinking and understanding about MDX has dramatically evolved over these years, and I did end up writing a book about it with completely different approach. Nevertheless, I decided to publish my early writings. When I read them today - they strike me as naive, simplistic and childish (not to mention numerous problems with English). Yet, for the most part they are not incorrect, and I decided to publish them "as is" without editing content, style, grammer etc. Perhaps this draft would be helpful for MDX beginners. Unfortunatelly, the diskette that I found did not have the latest version - and several chapters in the end are missing - well still something is better then nothing.

The draft can be viewed at the following URL: [http://www.mosha.com/msolap/articles/MDXForEveryone.htm](http://www.mosha.com/msolap/articles/MDXForEveryone.htm)

---

## Writing multiselect friendly MDX calculations

_Published 2005-11-18 14:09 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/11/18/writing-multiselect-friendly-mdx-calculations.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/11/18/writing-multiselect-friendly-mdx-calculations.aspx))_

One very common problem with authoring MDX calculations historically has been the behavior of these calculations when the user who browses the cube selects multiple members in the slicer as opposed to single one. Of course this functionality (usually called multiselect) is present in all of the major AS client tools - Excel, OWC, Panorama, Proclarity, various Excel Add-Ins, Data Analyzer etc. It often happens that MDX calculations which work fine in single member slice mode don't work that well when multiselect is used, or do work with multiselect by some dimensions, but not by others. The problems manifest themselves either as cell errors, or, worse, as wrong (i.e. non-intended) results. This problem is common, yet, to the best of my knowledge, it has not been addressed before. So calculation authors are left struggling to resolve it, and usual resolution is to ignore the problem, and hope that users won't do multiselect over offending dimensions. In this article I will try to address some of the typical scenarios where this problem can occur and recommend possible approaches for solution. I will use Foodmart 2000 database for examples, but most of the content applies to Analysis Services 2005 only.

Our first scenario will be calculation which requires scan of children/descendants of the current member in some hierarchy. Typical examples include

1. Count number of stores with declining sales compared to the previous time period:

   ```
   Count(Filter(Descendants(Store.CurrentMember, Store.[Store Name]), [Store Sales] < ([Store Sales],Time.PrevMember)))
   ```
2. Average sales count for products in the current category

   ```
   Avg(Descendants(Product.CurrentMember,Product.[Product Name]), [Sales Count])
   ```
3. Maximum store square footage

   ```
   Max(Descendants(Store.CurrentMember, Store.[Store Name]), Val(Store.CurrentMember.Properties("Store SQFT")))
   ```

When we use any of these calculated measures in Excel - they work fine. We can take the first one - Declining Stores Count - and put it into Excel PivotTable and do analysis by products. Here is how PivotTable looks like when we slice by stores in WA separately and stores in CA separately

| Time | Q3 |
|---|---|
| Store | WA |
|  |  |
| Declining Stores Count |  |
| Product Family | Total |
| Drink | 4 |
| Food | 5 |
| Non-Consumable | 4 |
| Grand Total | 5 |

| Time | Q3 |
|---|---|
| Store | CA |
|  |  |
| Declining Stores Count |  |
| Product Family | Total |
| Drink | 2 |
| Food | 1 |
| Non-Consumable | 2 |
| Grand Total | 2 |

But as soon as we try to analyze WA and CA together - in Analysis Services 2000 we get wrong results - counts are 0 everywhere, no matter what we choose:

> | Time | Q3 |
> |---|---|
> | Store | (Multiple Items) |
> |  |  |
> | Declining Stores Count |  |
> | Product Family | Total |
> | Drink | 0 |
> | Food | 0 |
> | Non-Consumable | 0 |
> | Grand Total | 0 |

To understand what happens behind the scenes, we need to investigate the MDX query that was generated by Excel when multiselect happens. The MDX query for the last report is following:

```
WITH MEMBER
  [Store].[XL_QZX] AS 'Aggregate ( { [Store].[All Stores].[USA].[WA] , [Store].[All Stores].[USA].[CA] } )'
SELECT
  NON EMPTY HIERARCHIZE(AddCalculatedMembers({DrillDownLevel({[Product].[All Products]})}))
    DIMENSION PROPERTIES PARENT_UNIQUE_NAME ON COLUMNS
FROM [Sales]
WHERE ([Measures].[Declining Stores Count], [Time].[1998].[Q3], [Store].[XL_QZX])
```

The key for the understanding is the query calculated member [XL_QZX] that is generated by Excel. It is Aggregate over WA and CA, and it is put into the WHERE clause of MDX query. Therefore, when AS needs to compute calculated measure [Declining Stores Count] - it applies the formula which refers to Store.CurrentMember. But Store.CurrentMember will be the XL_QZX calculated member - and trying to get its descendants at [Store Name] level will produce an empty set. Count of empty set is zero, this is why we are getting zeros everywhere - obviously not a desired answer. Other client tools generate similar MDX, in a sense that all of them create query calculated member in the Store hierarchy which does Aggregate over selected members - therefore same issue applies to all the client tools.

Now to make things more interesting, let's do the same exercise in Analysis Services 2005. If we migrate Foodmart 2000 cube to AS2005, define exactly same calculated measure for Declining Stores Count, and use same Excel - it will send exactly same query, but the result will be different. Instead of zeros, each cell will contain an error (represented as #VALUE! in Excel). The exact error message for the error says:

_The MDX function CURRENTMEMBER failed because the coordinate for 'Store State' attribute contains a set._

Wow - this is pretty interesting, what does this error means ? To explain what is going on, we first need to go to the OLEDB for OLAP specification, the section about WHERE clause. From the very first version, OLEDB for OLAP had a provision for provider to specify not just a single tuple in the WHERE clause, but a set. The thinking was that by using set in the WHERE clause client applications could implement multiselect functionality (actually sets in WHERE clause allow more then that, but this would be a subject for another article). I.e. the following SQL query

```
SELECT [Product Family], Sum(Sales) FROM Sales WHERE [Store State] = 'WA' OR [Store State] = 'CA' GROUP BY [Product Family]
```

would be written in MDX as

```
SELECT Measures.Sales ON COLUMNS, Product.[Product Family].MEMBERS ON ROWS FROM Sales WHERE {Store.WA, Store.CA}
```

However, neither OLAP Services 7.0 nor Analysis Services 2000 ever implemented sets in the WHERE clause, and as far as I know neither did any other OLEDB for OLAP or XMLA provider. Therefore, client applications were forced to use Aggregate query calculated member in the WHERE clause technique described above. Analysis Services 2005 has completed most of OLEDB for OLAP compliance, and properly implements sets in the WHERE clause. So the preferred technique for client applications developed for AS2005 for implementing multiselect is to use sets in the WHERE clause. It gives both performance benefits over using calculated members as well as allows some additional interesting functionality (which is subject for another article). But obviously we wanted AS2005 to work well with existing client tools too. Therefore, AS's query engine recognizes the shape of the queries where there is query calculated member doing Aggregate over constant single grain set, and this calculated member (or members if there are multiple multiselects in different hierarchies) is in the WHERE clause. And when AS detects this situation, it replaces the calculated member in the WHERE clause with the corresponding set. This leads to one of the most fascinated consequences for the calculation model: Current coordinate in the cube in fact is not limited by single value in each attribute. Some attributes can have multiple values - i.e. sets. (Again, it is actually even more generic then that, since sets can freely cross attribute and dimension boundaries, but for the subject of multiselects the above is enough). The sets in the coordinate are preserved throughout all the calculation execution. Many MDX functions don't have problems with it, however when it comes to things which rely on hierarchy current member - such as Store.CurrentMember expression - it doesn't know what to do - since there are multiple current members for that coordinate. While theoretically (and perhaps in some future version) CurrentMember can be generalized to work over sets - in AS2005 it simply cannot work, and therefore returns abovementioned error - current coordinate contains a set.

Now, equipped with all this knowledge we can start thinking how to rewrite the expression for our calculated measure in such a way that it will continue to work and work correctly in the presence of sets in the coordinates on Store hierarchy. The rewrite is actually quite easy, once we notice, that Exists function and EXISTING operator are generalization of hierarchy related functions such as Descendants. Indeed, the process of building an hierarchy is nothing more then applying Exists between attributes which build individual levels of that hierarchy. Therefore all members of the hierarchy exist with each other almost by definition. But the same step can be done in runtime as well - so all we need to do is to replace Descendants function with EXISTING operator. Therefore the rewritten expression for Declining Stores Count will look the following, and the multiselect report in Excel which failed before now is going to succeed and return correct results.

```
Count(Filter(EXISTING Store.[Store Name], [Store Sales] < ([Store Sales],Time.PrevMember)))
```

Now, one word of caution: In this scenario such rewrite might not be for free. It seems like it comes with the cost of doing EXISTING operator every time the calculation applies. Obviously, Descendants function appears to be more optimal, since all the Exists happened once during hierarchy processing and Descendants just navigates through precomputed hierarchy. This may or may not be noticeable performance difference. In general, if dimension has good attribute relationships defined, doing Exists is very fast. Also it is less of a problem when dimension is not big. So it seems that one needs to weight the usefulness of multiselect working properly vs. potential slowdown of the calculation. However, the performance perspective has another twist - it may happen that instead of slowing things down - it can actually speed them up ! This can be best explained in AS2000 terms. If we will take the AS2000 version of the calculation, and put one of the virtual dimensions off the Store, for example [Store Type], into slicer and select single member, say Supermarket - what would happen in AS2000 ? Well, since Store hierarchy wasn't changed, the formula will get all of the descendants of [All Stores] member, which would be every single store, and run Filter over them. Of course, through the magic of virtual dimensions the [Store Sales] values on the stores which aren't Supermarket will end up being NULLs - so the answer will be correct - but it will still scan all the stores. Even more significant - for our last formula - maximum of store square footage - slicing on [Store Type] will have no effect whatsoever, since while we are iterating over stores, we are not looking at cell values, but rather at member property - therefore the answer in this scenario won't be correct ! Now enter AS2005 - which automatically applies EXISTING while iterates over the set. What it means is that it won't even look at the stores which aren't Supermarket, because they don't exist with Supermarket - therefore the set to iterate over will be smaller, and performance will be better. (AS2005 query optimizer of course is smart about not applying EXISTING if it is not necessary, i.e. when navigating the hierarchy while all other attributes are at All etc.)

OK, now let's review another typical scenario, which doesn't involve getting descendants of a member, but rather looks at the current member and examine some property. One example would be to define the following calculated measure to be used perhaps in financial reports

```
CREATE MEMBER VAmount = Iif(Account.CurrentMember.Properties("Account Type") = "Expense", -Measures.Amount, Measures.Amount);
```

What this expression does is inverts the sign for the Amount measure for the Expense accounts. Now it is easy to see, that if multiple accounts will be selected by the user - both AS2000 and AS2005 will raise an error (but for different reasons - AS2000 will complain that "Account Type" property is not defined, and AS2005 about set in the current coordinate). In this example, it is very easy to rewrite the definition of the calculated measure not only to solve the multiselect issue, but also to avoid expensive .Properties call as well as redundant Iif checks. The technique will be easy again - we simply need to get rid of .CurrentMember references:

```
CREATE MEMBER VAmount = Measures.Amount;
(Measures.VAmount, Account.[Account Type].Expense) = -Measures.Amount;
```

This rewrite is more efficient and clear. In fact, Currency Conversion Wizard uses exactly same approach to define different conversion rules for different account types. One word of warning though - This approach will work flawlessly if Account is not Parent-Child. If Account is Parent-Child, then usually it is also OK, as long as there are no accounts of type Expense which have children/descendants of type Income or Flow etc or vise versa. Since in real-life Account dimensions it is usually true - this technique is safe to apply to Parent-Child.

In conclusion - we saw few examples, but what is more important, we understood what happens under the cover both in client tools query generation and in AS engine. Of course there are more scenarios which weren't reviewed here, but given the knowledge how things work - it shouldn't be a challenge to apply this knowledge to them.

---

## Analysis Services 2005 protocol - XMLA over TCP/IP

_Published 2005-12-02 01:48_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/12/02/analysis-services-2005-protocol-xmla-over-tcp-ip.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/12/02/analysis-services-2005-protocol-xmla-over-tcp-ip.aspx))_

It has been widely publicized that Analysis Services 2005 uses XML for Analysis 1.1 (XMLA) as its only network protocol for communication between client and server. XMLA is standard public protocol defined by XMLA council and full description can be found at [www.xmla.org](http://www.xmla.org/). However, while reading it, it becomes immediately clear, that the standard only discuss client server communication over HTTP only. Indeed, here is a small excerpt from the standard - "The specification is built upon the open Internet standards of HTTP, XML, and SOAP". XMLA uses SOAP and SOAP has standard binding to HTTP through the use of HTTP headers. However, while AS2005 can be configured to work over HTTP, the typical way of connecting to AS2005 is directly through TCP/IP. There is no standard binding of SOAP to TCP/IP in general, and in particular XMLA standard says nothing about it. So what we are going to do is to reveal piece by piece and layer by layer what happens on the wire when Analysis Services client (either OLEDB, ADOMD.NET or AMO) works with Analysis Services server through TCP/IP. By doing so, we will discover and discuss several important performance and security tradeoffs which are useful for tuning performance and for secure maintaining the server as well as for troubleshooting. I also have to disclose, that the TCP/IP protocol to AS is patented technology. It is not secret - because patents are public information - but it cannot be freely copied or reimplemented by 3rd party.

I will structure this article in a form of detective story. Armed with network monitor, we will intercept the communications and will analyze it. For the purpose of experiment, we will be studying the response MDX query sent to the Foodmart 2000 Sales cube migrated to Analysis Services 2005. I am using "MDX Sample" application which shipped with AS2000 instead of SQL Management Studio which shipped with AS2005. MDX Sample uses ADOMD which uses OLEDB as opposed to SQL Management Studio which uses ADOMD.NET. This is actually not the reason why I need to use MDX Sample, since both OLEDB and ADOMD.NET use exactly same wire protocol. The reason is that we will need to change some connection string properties while doing some experiments, and unfortunately it is not possible with SQL Management Studio.

So let's start by sending the following simple MDX query and watching what will come on the wire

```
SELECT Measures.MEMBERS on COLUMNS FROM Sales
```

What we get back doesn't look like XMLA message at all (here and below the non-printable binary characters are substituted with dot character)

```
....application/sx+xpress...e......d...Uy.8k..P...a:|.>.Oo..+.....M\.h6..a+..........e...p:.
.&..%B..R..9.J7'......F-..z...,..#....y..6X.gx..*.....d.....D....k.m..C...T........_......>z
#.L....4....j...Z....~.c..tl..3...%..H.....RQ......f%.fn....oR.\.%..g.X..o..u.`.}.{....~..~X
.7Is...-...P.5.2... .+Vm'.3.LU.W....&.......{.}.....6h..W..C.PD..2lM-....v<.t....._..f0g..n.
m.?.". .S33.....F.............2(.......6{......'.......`.....2.gCc..I.&..../..l).<....>v.m.O
..d..*.&)...-....M......q6...s./..A....P4..*..K..4.=....c...z...,.Q.b]9U........y'.i.."N}...
noi..K..r.lptl."3......cw...Y..R5.Q.H...1.........#...h..A....28}o.XC..Gu...(...N......s..~.
...{...5|Q0...W..U.i8su..!.J.Qs..K%....*.;9.i3....H......[7...tc......;.......]..U..t.v...;v
.lB...$...(z..D.......&..1...P.5R.of..b.:2..(.....Z1..zfY.n.6+../s}...ND..\.0.UD..p.|.!.....
./fQ.........0.S..N..v->..}..w..<.c"2t.......p.t{..1.}....88.A............&..i8x.z.vDQ.....<
.Q'.D[;HJ.....,...1`d\...i.x...G...E.P.O...?.^..8\.!.!.?..Nr2.ONa.|..JE...B....Q..f...R.1.d8
\.)....H_..Rn#....._..@.k$>.Ad...4'b..>....w.B..t..j.#...../..4mFY.Z/.* -......f.>.7R.~.j.by
9...\......un.._......t...[.P........."..S.3....J....'N.ne!T..@.......G...9.....F....)xA3.v.
.. N..c.....W}.f... G.\Rf..6.m.8.qB$....`...K..I....FV.6*..68..z...~..........!8..Ta.t..'.L.
f.$W....]....6oF..-....S..`6........'b/`W.o<......cQfR#..r..........kLY............d......e.
....I....j=3.ppf..0..!pn..u.....(.+...........=.....qo.tgu....,....e#..[.5-..aY7.........N.!
....M.........B.b`aJ9M|.!6....k..6..i.......6U......x....F...x.-....9.uo....{.g..p.n.m.....'
I..n.[V..;.g<..7.....g.S|..T(YW....4X6bL..]...}...........{.`.1.E.5...(....a....#.Y....OEM".
..e..|.e..*.>.*@nn...w=0..C@...wD...#..5v..8O.[.....uuB..'. i.....j..?.."....W..\..-m...%..x
.c........0.5.u...i..Q..9............vB......P.q=......Y.j..L.j.j...$.C..NU........4P..7b...
..&..;.u.h..WE4T..1.$.Q.<*..m...s1F.........ri18.G.k....F....j..ey0.]...j....V.CUZ.J.O.VE...
..~o...;.>....E#......4. .E.l..,...7..E..........X.:[...8...~5.X.U....p.E.Of..L...q.x..j~.b.
`.....KB..+......B.y^l...>...I<.b&.E.....ED..3..%b.......k.DM"..FB..#I|....u...A5........y..
!....o..:..=g.....(4....7.......#kG...s.$"...~.?..6....9%'FrE.......p..c...F...~....i..|U...
.x...].(..=C.|;u.EL.(.{.;...<..U\ .3...OG....v.;57...:.......&....._g......_pW.......D9.!..#
.....'j..J%.c.Z|........qo...n6[g..Km"...h......G...1.lcsDo#.....o..E.'.Em..E.........F....F
..r...A........AA.R.U!......O....x._..W..k..........e...... t.&E.KBt..U.K....A..E$...2i&...4
.J.\].o......UM...i..E.......h.{..u...JKb....s-....1.G$n...p.|.2_9.;.........%..cB..]..d.p..
...].'..6\K^..].n.]o}.gQ.D..T.W.>g.xYy...3...X...y.{...6;.j3...-i......:...D....E!..5.....3.
......q.AU}..=.....E..Z.T7.[.P..q..Y.......M.[...V..e.... ....N.S.A..TN.......#4.G.A....?...
...9.9.#..{qS..IB...`B.....@...D.Ps.4.;..M.....$......?4[.X...~..!w@.....!. =DU.h.n< <..i....~#....9...u3.;x6.$.x.*.....o....WR......j{ .). x.?c......L.Q...l.\#..#Z........:Yq.1[A.. A.(...B.z...X.)..`...n.J.?L .&a.H....$...{y..[*f.. ..o......a.ZD..0..?...N..N1....M).7.......pw.t...K.P.0^....oI.=".......XL.?.;._.$.49.a.(f...;" y..#...v.u.='.Hw@...%Y....[R...../..n...uKC...p..C.2a"(.Dy.x.Y}u..F......../.<..o...........e' ...g....)P.......<.DNm.]g9.{.{!c.U ....]..#%+U..KN.x.\8,......O:....|27..s.._0............%C.....EQ.=".S.a.P......$...O....\<." ....8.bCW..d.ys.~.K...(.J0}...z....h.....0F...y..........o.VU1.......+9......Y.Z...F....h.E. ... .n..TO..;.....[.Kw....?..A..A..p....!....L.-......5..n\!..6j).Z.....051A.V.Ys....V.v.... ...93.~....c||%..R....`...p.P..r.D....}...?................y........f.fkOG.5p.o*k..-.j.a.... ...I.='.......==.g..+......l.|.*....d...H..."...AM...t%CK.$.v%..n3.J.......e_.z..`......4..1.' vw...\I.gY.|..E1.?.9b.Q+......$P*C}^.2K..Q...?t&.-.<.......Wg}j.x$$o...JG..C...........^..E& ...^..gu..R....k.w..0x&7.D.?.h.0.$..<....~...F..0....eH -.g..:.K..v Z.l.L....@CB..B.....,Q..>
```

First few bytes where it says "application/sx+xpress" look meaningful, but everything else appears to be complete garbage. We will come back to the explanation of what the "application/sx+xpress" string means later. For now let's decipher the rest of the message. One hint into what is happening here is if you will try to send exactly same query to exactly same cube - you will see completely different content. This is because what we actually see on the wire - is encrypted content. That's right, by default AS2005 encrypts (and also digitally signs) all the network messages. You may have heard about Trustworthy Computing initiative which swept the entire Microsoft - well this is just one of the hundreds design changes that were made to the product. For encryption and digital signing of network messages AS uses encryption algorithm from the SSPI provider used for network authentication. By default in AS2005 the SSPI package is "Negotiate", which usually resolves itself to either Kerberos or NTLM, depending on how network is set up. In both of these cases encryption is done by symmetric encryption algorithm using the session key which is negotiated during authentication. The performance impact on both server and client CPUs for doing encryption/decryption is small - in my experiments it was below 5%, so it is usually a good choice to continue to have everything encrypted. In some scenarios, however, when response sizes are large and server is very loaded and the network is trusted, it may be beneficial to disable encryption or digital signing or both to improve performance. The level of encryption is controlled by the standard OLEDB property DBPROP_INIT_PROTECTION_LEVEL. Below is the excerpt from OLEDB documentation:

> Indicates the level of protection of data sent between client and server. This property applies only to network connections other than RPC connections; these protection levels are similar to those provided by RPC. One of the following:
>
> - DB_PROT_LEVEL_NONE — Performs no authentication of data sent to the server.
> - DB_PROT_LEVEL_CONNECT — Authenticates only when the client establishes the connection with the server.
> - DB_PROT_LEVEL_CALL — Authenticates the source of the data at the beginning of each request from the client to the server.
> - DB_PROT_LEVEL_PKT — Authenticates that all data received is from the client.
> - DB_PROT_LEVEL_PKT_INTEGRITY — Authenticates that all data received is from the client and that it has not been changed in transit.
> - DB_PROT_LEVEL_PKT_PRIVACY — Authenticates that all data received is from the client, that it has not been changed in transit, and protects the privacy of the data by encrypting it.

In OLEDB connection string as well as in ADOMD.NET this property is mapped to string **"Protection Level"**. Analysis Services supports the following values:

- "none" - however by default server will not accept non-authenticated clients, so specifying this value will fail the connection
- "connect" - only authentication is done, no encryption or digital signatures
- "pkt integrity" - messages are digitally signed but not encrypted
- "pkt privacy" - messages are both digitally signed and encrypted

The "call" and "pkt" values are not supported. As we mentioned before, "Protection Level=pkt_privacy" is the default, but now we will disable it by explicitly specifying "Protection Level=connect" in the connection string. Now after executing the very same MDX query, we will get different result.

```
....application/sx+xpress...w:..]..............1...0...U.T.F.-.1.6...)h.T..At..p.:./..s.c.h.
e.m.aX...xH.lH.ox.px.o...*.r.g:.../X.n.v(.l..p8./.......E..................n8.:..k..........
.BX.d.y.........&u..n.........-8.i..rp...f@.-x.o..:..-H.n..lp.sh.s...E..e....8.ux.e.R..s..o8
.sX..................../.5..\.\r..t...........0s....-:..d..ah.).q.....oH........V.n.....I.k.
Q....sH..........w......3(.].2@.0../.X.M.....L.S(.=.-X...tX.n..eo.dh...... o..'.. ..'......l
-@.g...........!.r....NX.mH...aX.........w.I.a.....X...t.#..m.Dx.f(.u...........qx...i..i..d
H....J.k...VE.'........ ..?'.....p..e..T@.pH. ........my...#.........MX.m.b(.r^....s0.q.u(..
...........&+b.........e./......#.#8..._...m..n.Oh.cH.r.............0..a.........u..b .9.dH.
d...p..oH...sW@.-.CX.n....tx........s.k..p........t..i`.S*............H......c...y.#t(...`..
...8.s0.....n.g...........P..q0........DX....`......I.A.v......ux.........,}{.[q@.i.....,...
(..+.Q..Q....T.........'."......e...,..........}s........G..Z.....p......c..._.s..U.......o.
E.7./....gx...0D..Z... .....S..t.......o..cp.0.!.......s.........z........j....[..C.......dX
.c...(...L..&G....U..i..n8....Z[.(.....f.."........4............S@.z..h......s..g8.I.I8.t..3
.x....O0.1O..f.o.....C..y..........W.F...E...7.)..i..L(./.....D8.t..U...2..........T........
..1?.....j..A.1Ts........]..._................3.G._..0k..+...!....B.P....C0.l.......o......:
.......]...!.]...a.?.i.w...........D........w.........9"....O..d....x...#.............+o8...
. .P'......c8.K.X....O'v.............H._.......D..a.(.t..H............ o#.....S)..$......x.%
..?......&..b.. ..Sx..7..O*...'.!.r9w.DG`.8.!..).E`.x.o../..n..l...W..`s..r......5.3H.YPg...
.........\ .W-..@.(."G._.a...@.. 7........).#......*.$......0...//.x.+..%..T...+..[h.e..s..a
.s.]...U?.,..&P..W......E..B(.R...."_...I.Q8.Eh.N.A..EH........dp....a.......C..p-f....+G..-
.'........C..P.(I.Ox.O....L......((..y./.L...w.ZV..L.......Y.uX.H./.)H..O..N............%...
DX..*.......U.0.*?..DX.SX.L..YX.Ih.F..:..=..*.A"....S..C.r8.{.k..[.3....tP.r..8..A.a.......1
.+..?....[...i...M..............j.........&../.............../....&...[..;...+..m...........
m...............c.{.o.&.....................O+.[...4d@.c....+.......'...+............7......
.?.....,..o...i.8!.......O....+...m..u9 ..Q.i./`.+.......&W........Q........I."_......%../..
.o...I. O.........O..+.W.s..+........!......-......Y..{....m..............o.......88....o...
.....+.[...)..A.4rX...+.............................(P........e..........H7.......o.....+.2E
...4yw.. ..e.t..`..2....k......27................2_../....2......o....8.O...N............O.+
.[.G....r......+...."+.......).m./...............#../..O..y.hf....N....j...?.._.+...A....mi.
... ..I.t...#.......[...'..{...]........HDO.._...$........O.....4?..._...?........+.[..e..r
.y0...K.eA.+........X....K.Y...._......(?......#....h7.O../.....}/...........o.+.[...Fr.....
. 8.A5Sp.F.T..+..O.....)[......g..;.).../...Y.X'.......(O..........(.....O........+hw...M...
+........3.........I..].O.....H.......H'../..........t.............&Q.....f0.`.2.,..V.'l....
e...3.-P...AP.U..`..F.(tp.?.4..8....R..Ap.Th.D.....8_%........m......5./...C..L.._..R.......
.w...........6.0....{.1.x.7.1.....@..TX.p.+...8..2.......9.3..M....TeP.b(.r..:.4.&..T.._.Up.
.Cy................._....L(....sv..ifp.....0.;...3...G..CH...A................&s......Q.'...
........U..............o:(m..s.... ..e....'..'..w..3..Y.....2l..H.;.A...*..}]..s.......... \
.. +.(<.)x.....8........YH..Pi.&x.1.9......7x....u.......o.]....d...ch...+. ..s.......N..`..
.........;.....wm..?...dh.].;.........y..........................I............x=/....m.... .
...................'[....;. _...y..g......'.....?....O.Z.. ................?.......f...+...O
......W..y...........c}$l.ov... ?.....G.........../..-....?....h..k......Y............../...
&..TH.pH................y..&............0.Ga.DH...HW;.5....x.<.6...5.7..0@>-.0..TH..jQ.A....
..2.6..,(97.3..0....6q.1r.=.i....u.2...*.5p.68.7p.2..u.2r..[.B.?!r..$`.6..,B.8..18...%@.C3..
.5S........8p.8...=$.4!......k......3..9.....T6h.0..9(.........@..
```

Well, the result is different, but it still doesn't look like XMLA message - it still looks mostly like garbage. Only in the first row we see something that remotely resembles the string "1.0 UTF-16 http://schemas.xmlsoap.org", however the further we move through that string, the more distorted it becomes. For example, instead of "http:" it looks like "hTAtp:" and "xmlsoap" part is almost not recognizable. What happens now is that the XMLA message gets compressed before it is sent over the network. The patented compression algorithm that Analysis Services uses is an adaptive one - this is why the beginning of the message still can be read in clear, but quickly the algorithm picks up and the stream becomes very well compressed. Since XMLA responses can be quite big and may contain a lot of strings - compression of the messages should improve performance of the network transmission. This is especially true for the WANs and other low bandwidth networks. However, compression (and decompression) are not for free - they do take CPU time. Analysis Services supports 10 levels of compression which offer tradeoff between size and speed. The compression level can be controlled by means of connection string property **"Compression Level"**. Integer values from 0 to 9 are valid compression levels. The default compression level is 9, and it can be changed at the server by changing the server config property Network\\Responses\\CompressionLevel. Note, that the encryption was done on top of compression and not vice versa. There are good reasons for that. One reason is to do with performance - because encryption tends to add entropy to the data, and data with higher entropy is not compressible as well as data with low entropy. Another reason is to do with security - it is harder for the attacker to try to break encryption when more parts of the encrypted message are not known. With XMLA there is a big percent of the response which can be predicted - all the XMLA standard tags - , , etc. When the data is compressed such attacks are harder to mount. Sometimes it may be useful to turn compression off completely - for example for troubleshooting - this can be achieved by connection string property **"Transport Compression"**. The two valid values are (note that they are case sensitive)

- "None" - for disabling compression
- "Compressed" - for enabling compression
- "Default" - for default behavior (same as "Compressed" in this version)

It is important to note here, that everything that we said about compression, applies by default only to server responses, but doesn't apply to client requests. By default no matter what properties are set - the requests are always uncompressed. The reasoning for such behavior is because of the observation that requests are typically small (just the content of MDX query) and responses are large. But why not to compress the requests anyway - even if they are small - what's the harm in it - you may ask. Here we need to be reminded about Trustworthy Computing again. The server is designed to be robust and withstand hackers attacks to break it. One of the common techniques to achieve this goal is called Reducing Surface Area of Attack. By default server simply doesn't even accept requests which are compressed, therefore if somebody will find security hole in the decompression algorithm - he won't be able to exploit it to attack the server. Of course we hope that no such hole would be ever found, but by disabling decompression code on the server we create additional layer of defense. The assumption that requests are small is usually a correct one, however, there are few scenarios when requests can become quite big. The most important scenarios probably are

- Pipeline processing - when Integration Services pipeline pushes data to Analysis Services either for cube processing or mining model training
- Massive cell writeback - when client application updates a lot of cells and sends them to the server
- Frequent creation of complex UDMs - when XML DDL which defines UDM becomes very big and is sent to the server frequently
- Certain data mining scenarios - again when there is a lot of data to be pushed to the server

If you ever run into this or similar situation, you can always change the default server behavior by changing the following server config property "Network\\Requests\\EnableCompression" from the default value 0 to value 1. Now to continue our investigation of AS protocol let's connect with connection string "Protection Level=connect;Transport Compression=None" and again execute our MDX query. This time the response is notably bigger since no compression was applied to it. Therefore we will only paste here the first few bytes

```
....application/sx.........1...0...U.T.F.-.1.6...)h.t.t.p.:././.s.c.h.e.m.a.s...x.m.l.s.o.a.
p...o.r.g./.s.o.a.p./.e.n.v.e.l.o.p.e./...s.o.a.p...E.n.v.e.l.o.p.e..........x.m.l.n.s.:.s.o
.a.p........)h.t.t.p.:././.s.c.h.e.m.a.s...x.m.l.s.o.a.p...o.r.g./.s.o.a.p./.e.n.v.e.l.o.p.e
./...B.o.d.y.........&u.r.n.:.s.c.h.e.m.a.s.-.m.i.c.r.o.s.o.f.t.-.c.o.m.:.x.m.l.-.a.n.a.l.y.
s.i.s...E.x.e.c.u.t.e.R.e.s.p.o.n.s.e.........x.m.l.n.s........&u.r.n.:.s.c.h.e.m.a.s.-.m.i.
c.r.o.s.o.f.t.-.c.o.m.:.x.m.l.-.a.n.a.l.y.s.i.s...r.e.t.u.r.n.........0u.r.n.:.s.c.h.e.m.a.s
.-.m.i.c.r.o.s.o.f.t.-.c.o.m.:.x.m.l.-.a.n.a.l.y.s.i.s.:.m.d.d.a.t.a.s.e.t...r.o.o.t........
...0u.r.n.:.s.c.h.e.m.a.s.-.m.i.c.r.o.s.o.f.t.-.c.o.m.:.x.m.l.-.a.n.a.l.y.s.i.s.:.m.d.d.a.t.
a.s.e.t...x.m.l.n.s.:.x.s.i........)h.t.t.p.:././.w.w.w...w.3...o.r.g./.2.0.0.1./.X.M.L.S.c.
h.e.m.a.-.i.n.s.t.a.n.c.e...x.m.l.n.s.:.x.s.d........ h.t.t.p.:././.w.w.w...w.3...o.r.g./.2.
0.0.1./.X.M.L.S.c.h.e.m.a... h.t.t.p.:././.w.w.w...w.3...o.r.g./.2.0.0.1./.X.M.L.S.c.h.e.m.a
...x.s...s.c.h.e.m.a..........t.a.r.g.e.t.N.a.m.e.s.p.a.c.e........0u.r.n.:.s.c.h.e.m.a.s.-.
m.i.c.r.o.s.o.f.t.-.c.o.m.:.x.m.l.-.a.n.a.l.y.s.i.s.:.m.d.d.a.t.a.s.e.t...e.l.e.m.e.n.t.F.o.
r.m.D.e.f.a.u.l.t.........q.u.a.l.i.f.i.e.d....0u.r.n.:.s.c.h.e.m.a.s.-.m.i.c.r.o.s.o.f.t.-.
c.o.m.:.x.m.l.-.a.n.a.l.y.s.i.s.:.m.d.d.a.t.a.s.e.t...x.m.l.n.s.:.x.s........ h.t.t.p.:././.
w.w.w...w.3...o.r.g./.2.0.0.1./.X.M.L.S.c.h.e.m.a....c.o.m.p.l.e.x.T.y.p.e.........n.a.m.e..
........M.e.m.b.e.r.T.y.p.e....s.e.q.u.e.n.c.e.........a.n.y.........n.a.m.e.s.p.a.c.e......
...#.#.t.a.r.g.e.t.N.a.m.e.s.p.a.c.e...m.i.n.O.c.c.u.r.s.........0...m.a.x.O.c.c.u.r.s......
...u.n.b.o.u.n.d.e.d...p.r.o.c.e.s.s.C.o.n.t.e.n.t.s.........s.k.i.p......a.t.t.r.i.b.u.t.e.
..........H.i.e.r.a.r.c.h.y...t.y.p.e.........x.s.:.s.t.r.i.n.g..........P.r.o.p.T.y.p.e....
..e.l.e.m.e.n.t...........D.e.f.a.u.l.t.....0..........n.a.m.e.....x.s.:.s.t.r.i.n.g...u.s.e
.........r.e.q.u.i.r.e.d.........t.y.p.e.....x.s.:.Q.N.a.m.e..........T.u.p.l.e.T.y.p.e.....
.....M.e.m.b.e.r......M.e.m.b.e.r.T.y.p.e.....u.n.b.o.u.n.d.e.d...........M.e.m.b.e.r.s.T.y.
p.e..........M.e.m.b.e.r......M.e.m.b.e.r.T.y.p.e.....0.....u.n.b.o.u.n.d.e.d..........H.i.e
.r.a.r.c.h.y.....x.s.:.s.t.r.i.n.g.....r.e.q.u.i.r.e.d...........T.u.p.l.e.s.T.y.p.e........
..T.u.p.l.e.....T.u.p.l.e.T.y.p.e.....0.....u.n.b.o.u.n.d.e.d.......g.r.o.u.p.... ......S.e.
t.T.y.p.e....c.h.o.i.c.e....!........M.e.m.b.e.r.s.....M.e.m.b.e.r.s.T.y.p.e.........T.u.p.l
.e.s......T.u.p.l.e.s.T.y.p.e.........C.r.o.s.s.P.r.o.d.u.c.t.....S.e.t.L.i.s.t.T.y.p.e.....
....U.n.i.o.n........r.e.f...."....S.e.t.T.y.p.e.....0.....u.n.b.o.u.n.d.e.d.............S.e
.t.L.i.s.t.T.y.p.e........S.e.t.T.y.p.e.....0.....u.n.b.o.u.n.d.e.d.........S.i.z.e.....x.s.
:.u.n.s.i.g.n.e.d.I.n.t..........O.l.a.p.I.n.f.o..........C.u.b.e.I.n.f.o............C.u.b.e
.....u.n.b.o.u.n.d.e.d............C.u.b.e.N.a.m.e.....x.s.:.s.t.r.i.n.g.........L.a.s.t.D.a.
t.a.U.p.d.a.t.e.....0.....x.s.:.d.a.t.e.T.i.m.e.........L.a.s.t.S.c.h.e.m.a.U.p.d.a.t.e.....
0.....x.s.:.d.a.t.e.T.i.m.e...............A.x.e.s.I.n.f.o............A.x.i.s.I.n.f.o.....u.n
.b.o.u.n.d.e.d............H.i.e.r.a.r.c.h.y.I.n.f.o.....0.....u.n.b.o.u.n.d.e.d............#
```

Now this looks much more human readable then before. The reason for the dot after every character is because all the strings are in Unicode, and therefore their second byte is NULL. But otherwise what we see here looks very much like SOAP Envelope with the content looking like XSD schema for the MDDataSet result - just like in the XMLA 1.1 spec. However, there is still one strange thing about this result. We would expect XML, which means familiar \< and > brackets around tags - and they are nowhere to be seen. To make things even more interesting, let's take a look at the end of the message, where we should have CellData section containing actual cell values.

```
.......C.e.l.l.D.a.t.a.....;.5..C.e.l.l.....<.6...5.7..0...-.....TH.A......2.6.6.,.7.7.3...0
.0....6.7..1...-.=.i....A......2.2.5.,.6.2.7...2.3....6.7..2...-..[.B.?!A.....$.5.6.5.,.2.3.
8...1.3....6.7..3...-.5S...........8.6.8.3.7....6.7..4...-.....k..A......3.3.9.,.6.1.0...9.0
..........
```

This is even more interesting - note only \< and > are missing, but all the XML tags such as , , as well as attributes such as - everything is missing. There is single CellData tag and single Cell tag, but there are no closing tags. And the result contains some binary characters as well. All this is pretty strange, after all we removed all the layers which could add binary content - such as compression and encryption - so we should get clear XML now. Well, we kind of got XML here (or, more precisely, we got XML Infoset). There are many different encoding for XML, two most popular being UTF-8 and UTF-16. However, there are more encodings, and there is no reason why someone wouldn't come up with new encoding. So this is exactly what AS does. By default it uses proprietary encoding called SX. It is exactly same encoding that SQL Server uses when it communicates with its OLEDB driver when it sends results for the SQL SELECT statements which use "FOR XML" clause. I have heard people calling it sometimes "binary XML", but I really don't like this term. There is a lot of confusion around this term with many different people calling many different things "binary XML" - now W3 standard body has a special working group to study "binary XML". Analysis Services simply uses encoding called SX to encode XML. The way SX works is maintains a dictionary for things like XML tags, namespaces attribute names etc - so the actual string would appear only once, and after that it is encoded in the dictionary. Closing tags are never emitted, because of the symmetry property in XML. These things mostly help with the size of the message, but what perhaps is even more important is that SX encoding is XSD schema aware which means that elements are stored in their native data type. To explain this with example - suppose we have element with name Value and type double. In UTF-8 encoding it would look something like

```
3.3961089640000253E5
```

As you can see the actual element value has been converted to (rather lenghty) string. However with SX encoding this example would look like just 8 bytes holding the actual binary representation of the value. This goes beyond just saving space - it actually saves CPU time and memory copying - since none of the cell values need to be converted to strings for sending out into request - they are just sent in their native representation. The data type awareness is, in my opinion, the most important characteristics of SX encoding. Of course if the data type of the element is string - then it will be a string. SX encoding only works with Unicode strings, which is natural fit for AS, since it also keeps all of its strings in Unicode. It is possible to control which encoding AS will use by means of connection string property **"Protocol Format"**. It can be one of the following values

- "XML" - UTF-8 encoding is used
- "Binary" - SX encoding is used (the value name is unfortunately confusing)
- "Default" - the default behavior (same as "Binary" in this version)

The same comment about responses vs. requests which was done in the compression section also applies here. By default server doesn't accept requests in SX encoding - but pretty much in the same cases where you would want to enable compression on requests you would want to enable SX encoding on requests as well. This is done by changing server config property with misleading name Network\\Requests\\EnableBinaryXML from default value 0 to value 1. We can now connect again to the server this time using new connection string "Protection Level=connect;Transport Compression=None;Protocol Format=XML" and send our query. This time the result looks like following (middle section skipped for brevity):

```
................text/xmlAll Store Size in SQFT[Store Size in SQFT].[(All)]01000[Store
Type].[All Store Type]All Store Type[Store Type].[(All)]01000<
CellData>2.66773E5266,7
73.002.2562723359999983
E5225,627.235.652381299999928E5$565,238.1386837868373.3961089640000253E5339,610.90
```

This now looks very familiar - it is a classic XMLA response in MDDataSet format and UTF-8 XML encoding. One interesting thing to discuss between SX and UTF-8 encodings is that in SX, as we noted above, all the strings are in Unicode, therefore taking twice as much space as those in UTF-8. So it may seem that UTF-8 could be a better encoding, especially if there are a lot of strings in the resultset, since it will be smaller. In practice. however, since AS keeps all of its strings in Unicode, when UTF-8 is used - it spends CPU time to convert from Unicode before sending, and back to Unicode upon receiving. And since by default the message is being compressed - all these extra NULL bytes get eliminated anyway.

So now that we uncovered all of the layers, let's discuss the actual binding of XMLA message to the TCP/IP protocol. We know that for HTTP this is done through HTTP headers, and there is no standard binding of SOAP to TCP/IP. Actually, at some point (around year 2000 when we started Yukon), there was an attempt to standardize SOAP bindings to TCP/IP through protocol called DIME. You can find description of DIME here - [http://msdn.microsoft.com/msdnmag/issues/02/12/DIME/default.aspx](http://msdn.microsoft.com/msdnmag/issues/02/12/DIME/default.aspx) and the formal specification here - [http://www.gotdotnet.com/team/xml_wsspecs/dime/draft-nielsen-dime-01.txt](http://www.gotdotnet.com/team/xml_wsspecs/dime/draft-nielsen-dime-01.txt). This spec never made it into real standard and expired (in favor of WS-Attachments I suppose), but Analysis Services successfully adopted it - this simple and lightweight protocol really fit all the needs without unnecessary overhead. So now it should be clear what are these few bytes at the beginning of each response - it is the DIME header, and the strings that we saw at the beginning are DIME TYPEs. This is why compressed and SX encoded message had DIME type "application/sx+xpress", but when we removed compression it became "application/sx", and finally in the clear text encoding it was "text/xml".

In the closing I summarize that we saw some of the details of what exactly goes on the wire when client connects to the server over TCP/IP, we learned several connection string properties and server config properties which affect the data format, we discussed security and performance implications of such changes and justifications for the default values. Please remember, that all the discussion was about TCP/IP protocol, and when Analysis Services is set up over HTTP - the picture is different, although there are some similarities in the stack - perhaps separate article is warranted to discuss what happens exactly with HTTP. Also note that this information applies to the versions of OLEDB and ADOMD.NET which shipped together with Analysis Services 2005. You may know that there is version of ADOMD.NET which shipped about year and half ago on the Web. It can connect to the AS2005 server, and it can take advantage of some layers discussed here (such as encryption), but it doesn't have support for other layers (compression and SX encoding) therefore when AS2005 server detects that it works against that early version of ADOMD.NET, it downgrades protocol to text/xml. Therefore for better performance it is recommended to upgrade ADOMD.NET to the newer version.

Hopefully armed with all the information in this article, the Analysis Services protocol will become demystified for you and you will be able to apply this knowledge in the real-world settings.

---

## Performance of multiplication in MDX

_Published 2005-12-06 19:11 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/12/06/performance-of-multiplication-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/12/06/performance-of-multiplication-in-mdx.aspx))_

What can be simpler then the expression A\*B. Yet there is enough interesting staff going on around it to warrant an article. By investigating this simple expression we will get an insight into Analysis Services MDX query optimizer, discuss performance implications and even discover that A\*B is not always the same as B\*A ! Multiplication is obviously a common operation which arises in variety of problems. However, the most interesting case for the purpose of our discussion is when the operands of the multiplication come from different granularities. This often happens while doing financial allocations, but we will take even more common scenario - currency conversion. In the simplest setup of currency conversion, we will have two measure groups:

1. Sales measure group - which records sales transactions.  
   Measures: Sales  
   Dimensions:

   - Date
   - Customer
   - Product
   - Seller
   - Currency
   - Promotion
   - ...etc
2. Currency measure group - which has currency exchange rates. Assuming that rates vary by days and by countries, we will have the following  
   Measures: Rate  
   Dimensions:

   - Date (granularity attribute Day)
   - Seller (granularity attribute Country)

Let's assume that the currency conversion that we are performing here is many to one type, i.e. we record the currency of the transaction, but want to report in single currency (for example in US Dollars) and the currency exchange rate table have the rates between different currencies and US Dollar. Then the MDX Script fragment which will perform this conversion will look like following:

```
SCOPE (Leaves([Date]), [Seller].[Country].[Country]);
  [Measures].[Sales] = [Measures].[Sales]*[Measures].[Rate];
END SCOPE;
```

Let's notice, that granularity of Currency measure group is higher then granularity of Sales measure group, therefore there will be a lot of cells in Sales which aren't covered by Currency (i.e. when we look at Products, Customers or go below Country in Seller dimension). We assume that we can still freely multiply by [Measures].[Rate] at these cells even though rates aren't dimensioned by Product, Customer etc because the IgnoreUnrelatedDimensions property on the Currency measure group is set to true. This causes the exchange rates to be virtually copied to the unrelated cells. If this property wasn't set to true, we would need to write the following.

```
SCOPE (Leaves([Date]), [Seller].[Country].[Country]);
  [Measures].[Sales] = [Measures].[Sales]*ValidMeasure([Measures].[Rate]);
END SCOPE;
```

(P.S. It actually could be a good idea to use ValidMeasure in this scenario always, regardless of IgnoreUnrelatedDimensions setting, since this will give performance boost, since ValidMeasure function gives more metadata to the query optimizer, but performance of ValidMeasure is probably subject for another article).

Now, let's consider the following query

```
SELECT [Measures].[Sales] ON COLUMNS, [Product].[Product].MEMBERS ON ROWS FROM Sales
```

This query has granularity of [All Dates] and [All Sellers] - therefore the calculation which was done on the leaves of Date and on Seller's Country needs to be aggregated up. The most straightforward approach would be to iterate over every day and every country, perform the multiplication of Sales by Rate and sum up the results. Let's assume that we store data for 3 years - it will be about 1000 days, and we operate in 10 countries. This means that we need to iterate over 10000 cells. For our query - this needs to be done for every single product. Assuming that we have 1000 products - this will mean 10,000,000 iterations. Analysis Services 2000 works this way. However, Analysis Services 2005 query optimizer can perform such calculations much more efficiently. First, it notices, that for A\*B will be NULL if either A or B is NULL. And since summing up NULLs doesn't change the sum, the query optimizer knows that it is free to skip the cells which are guaranteed to have NULLs in them. Next, it is going to use the fact, that Analysis Services storage and data caches are optimized for sparse data - i.e. they don't contain records for which there is no data - i.e. don't contain records which would have the NULL measure values (well, this last statement is not always true, but for the purpose of this discussion it is). Therefore we can represent the operands as relations (the way the relation is defined in the relational model):

| Relation Sales |  |  |  |
|---|---|---|---|
| Product | Day | Country | Sales |
|  |  |  |  |
|  |  |  |  |

| Relation Rate |  |  |  |
|---|---|---|---|
| Product | Day | Country | Rate |
|  |  |  |  |
|  |  |  |  |

Here attributes Product, Day and Country form a key in both relations. Therefore, the problem is really reduced to the simple join between the two relations. In SQL it probably could be written as

```
SELECT Product, Sum(ConvertedSales)
FROM
(
  SELECT Product, Day, Country, Sales*Rate AS ConvertedSales
  FROM Sales, Rate
  WHERE Sales.Product = Rate.Product AND Sales.Day = Rate.Day AND Sales.Country = Rate.Country
)
GROUP BY Product
```

Query engine now needs to implement this join. Analysis Services chooses hash-join algorithm for this scenario. In hash-join, we need to iterate over one relation and then do hash search in the other relation with the same key. It is clear that the performance will be better if we chose to iterate over smaller relation and do searches into the bigger relation. Let's take our example and analyze it - which relation is smaller in our case. The answer feels at first somewhat non-intuitive - because the Sales relation is the smaller one, and Rate relation is bigger one. I say it is not intuitive, because definitely the Currency measure group has fewer records then the Sales measure group. However, Currency measure group is dense one while Sales measure group is sparse one. This means, that in the Currency measure group we have record for every possible combination of Day and Country. And since through either IgnoreUnrelatedDimensions property or through ValidMeasure function these values are populated for every Product as well - therefore Rate relation is very dense and contains record for every possible combination of Product, Day and Country. Sales relation, on the other hand, is sparse, because we didn't sell every product every day in every country. It is clear, that the Sales relation will always be smaller then the Rate relation. It is obvious to us now, but how does query optimizer knows about it ? In RTM version of Analysis Services, query optimizer always chooses to iterate over relation indicated by the first operand. Let's assuming that there were 10,000 product sales by day by country. Therefore if we write the expression as [Measures].[Sales]\*[Measures].[Rate] - we will iterate over Sales relation, therefore in order to compute our query only 10,000 iterations will be required - dramatic improvement over 10,000,000 that we counted with the previous approach. Expression [Measures].[Rate]\*[Measures].[Sales], on the other hand, will iterate over Rate relation, which is 100% dense - and this will lead to about 10,000,000 iterations again. (In SP1, the query optimizer can analyze the metadata about the relations before applying the join, so it is more intelligent, but the better solution which uses statistics is in plans for the next version).

The lesson that we learned here is that when using A\*B expression, you need to use the sparser variable as first operand and denser variable as the second operand. Analysis Services built-in Currency Conversion wizard, for example, knows about this, and carefully chooses the order of operands in the generated MDX Script. Hopefully this article demystifies a little bit how AS query engine works, and this information can now be applied to more complex expressions, such as A+B and A-B.

---

## Default members, MDX Scripts, Security, KPIs and Perspectives

_Published 2005-12-31 00:00 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2005/12/31/default-members-mdx-scripts-security-kpis-and-perspectives.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2005/12/31/default-members-mdx-scripts-security-kpis-and-perspectives.aspx))_

What happens to the cube after the processing is complete but before cube is ready for the querying ? There are actually quite a few steps that should be taken in order to prepare the cube, like create calculated members and named sets, apply security, factor in actions and KPIs etc. In this article we will provide an overview of the most important steps and discuss issues directly following from how these steps are done and how the ordering of these steps is important.

**Cube initialization sequence**

At the very high level the following events happen before cube becomes available for querying:

- System determined default members are applied
- MDX expressions for user specified default members in DDL are evaluated
- User specified default members are applied
- MDX expressions for dimension security (allowed set, denied set etc) are evaluated.
- MDX expressions for dimension security default members are evaluated
- Dimension security is applied to all attributes
- Default members are adjusted if necessary (if default member became secured)
- Dimension security visual totals are applied
- MDX Script is executed
- KPI driven calculated measures are created
- Actions are added
- Cell security is applied
- Perspective measures restrictions are applying
- Default measure is adjusted to the perspective

We will go now over each and every step and briefly discuss it.

**System determined default members are applied**

This is kind of bootstrapping process. We really need to set up an execution context before we can go ahead with following steps. Many of the following steps require evaluation of various MDX expressions, and MDX expression always relies on the current coordinates. These coordinates need to be initially set to something. You may ask why not to use directly default members from DDL. The answer is that these could be by themselves MDX expressions, which need to be executed in some context, so we get Catch 22. How does the system determines the "system determined" default members ? Strictly speaking, this could be arbitrary, therefore no application should ever rely on the exact details. But currently the algorithm is following

- If the attribute is aggregatable (i.e. IsAggregatable=true), then the All member will be chosen as a default member on that attribute
- If the attribute is not aggregatable then some random member from this attribute will be chosen as a default member. Usually this random member is the first member which was seen during attribute processing, and since AS doesn’t issue ORDER BY statement for attribute processing there is no way to tell which member would be “first”.
- For the default measure, the first non-hidden measure is chosen. If all measures are hidden, then the first measure is chosen. “First” here refers to the first measure in the measures collection in AMO and DDL (but not in MDSCHEMA_MEASURES, which is always alphabetically sorted).

**MDX expressions for user specified default members in DDL are evaluated**

From the previous paragraph, it is obvious, that normally the user will always want to overwrite the [almost random] system selection of default members on non-aggregatable attributes. And perhaps the default measure as well (although this one is not as random). Default members can be MDX expressions, and they are evaluated in the context of the system determined default members established at the previous step.

But things are not as simple as they look. Let’s consider a simple example. Have you tried to define default member in measures one of the dimensions (dimension attributes really) to be a calculated member ? If you do it by using Analysis Services 2005 UI from BI Studio – you will get an error similar to this one:

```
DefaultMeasure: Member object ‘Profit’ not found when parsing [Measures].[Profit]
```

What is going on ? Is it a bug ? It very well might be perceived as a bug, especially given a fact that in Analysis Services 2000 UI Analysis Manager such operation worked fine. But actually, amazingly enough, from the engine perspective, this is not a bug – it is By Design behavior. And, of course, it is possible to set default members to be calculated members – it’s just that the UI for it is not obvious. I agree that for the user, trying to change default member through the property called "Default Member" is the most natural thing to do, and it appears as a bug when it doesn’t always work, but there is an explanation. What happens here is the order of applying default members vs. executing MDX Script. The default members specified by the user in UI get translated into attribute property DefaultMember or cube property DefaultMeasure in DDL, and they are applied **before** MDX Script is executed. Since all calculated members are created inside MDX Script, if default member refers to calculated member – the error is raised, because there are no calculated members yet. This isn’t the only scenario when such an ordering is not desired. In my book, "Fast Track to MDX", there is chapter about default members, and the example we give there is to set the default member of the Time dimension at the latest day for which there is a data in the fact table and it works with any cube in which this dimension is used, even if different fact tables have different latest date recorded. This is achieved by the following MDX expression for AS2000:

```
Tail(Filter(Time.Day.MEMBERS, NOT IsEmpty(Measures.DefaultMember)),1).Item(0).Item(0)
```

By the way, in AS2005 this expression could be simplified to

```
Tail(NonEmpty(Time.Day.MEMBERS),1).Item(0)
```

However, this won’t work in AS2005 for the same reason – since default members are evaluated before MDX Script was executed – it means that the CALCULATE statement wasn’t executed yet, therefore most of the cells in the cube are still empty, therefore Filter (or NonEmpty) function will return empty set, and default member cannot be NULL. On the other hand evaluating and applying DDL default members after MDX Script execution has its drawbacks. For example, the named sets and SCOPE subcubes need a context to be evaluated in, and the default members need to be factored in it. So there is really no "right" decision whether or not to apply DDL default members before or after MDX Script – either way, there will be scenarios when it will be wrong. And sometimes it is desirable to set default members in the middle of MDX Script, such that calculations before affect it (like CALCULATE) and calculations after are affected by it (named sets). Or even for different attributes default members should be set at different points of the MDX Script. It is, of course, possible to do – from the engine point of view pretty much the same way as it was done in AS2000. In AS2000 setting default members in the UI of Analysis Manager simply generated new ALTER CUBE command in the cube commands collection. Same can be done in AS2005, only that instead of collection of commands we have more convenient MDX Script itself. So what user needs to do is to insert into MDX Script at the right place (say, at the end of MDX Script) the appropriate ALTER CUBE statement, like the following example

```
ALTER CUBE CURRENTCUBE UPDATE DIMENSION Measures, DEFAULT_MEMBER=[Measures].[Profit]
```

One nice touch about ALTER CUBE statement, is that it operates on the hierarchy, therefore it allows setting default member on multiple attributes in one statement. (Of course, if all levels in the hierarchy have their underlying attributes defined relationships between each other – this is a moot point, because changing default member on one such attribute will anyway affect the others).

The disadvantage of using ALTER CUBE statement in the MDX Script is that it needs to be added to the MDX Script of every cube where the default member needs to be set. However, it also can be argued, that in this case anyway default member depends on the MDX Script (either by being a calculated member or derives from the calculations) and therefore probably should be tailored separately to each cube anyway.

As we have explained above, the MDX expressions for attribute default members in DDL should be such that they can be evaluated without cube context. For example, if Year is non aggregatable attribute, and we want to set default year to be the last year from the dimension, then the following expressions are fine:

```
Tail(Time.Year.Year.MEMBERS,1).Item(0)
```

```
Time.Year.Year.MEMBERS.Item(Time.Year.Year.MEMBERS.Count-1)
```

Or if we want to tie it to the current year, then

```
StrToMember("[Time].[Year].[Year].["+DatePart("YYYY",Now())+"]")
```

or, even better, call to the server stored procedure which returns the member object for the Year hierarchy based on whatever logic the designer put into this stored procedure

```
GetDefaultYear()
```

All these expressions don’t need to get anything from the cube, so they are fine.

**User specified default members are applied**

Default members evaluated in the previous step are applied to the context. It is important to separate these two steps, although it seems natural to combine them together. However, default members are evaluated in isolation one from another. Therefore, until all the expressions are evaluated, they are not applied.

**MDX expressions for dimension security are evaluated.**

Dimension security is applied **before** the MDX Script is executed. Therefore all the static expressions inside MDX Script (such as named sets and calculation SCOPE subcubes) will be resolved in the context of dimension security. In dimension security you can use arbitrary MDX expressions for specifying allowed and denied sets. The UI normally generates simple member enumeration sets, but using Advanced tab you can define more complex set expressions. At this point, the system already determined all the roles to which the user belongs (called active roles), and it evaluates all the MDX expressions for all AttributePermission objects at all active roles. These expressions are resolved in the context of the current user, therefore function Username resolves to that user. But not only that, also if you are using stored procedure inside MDX expressions for dimension security, and this stored procedure has ImpersonationLevel=ImpersonateCurrentUser, then it will work as well. Both of these things are the foundation for the dynamic dimension security techniques. More information about it can be found at http://www.mosha.com/msolap/security.htm.

**MDX expressions for dimension security default members are evaluated**

Dimension security can specify its own default members. This feature is more about personalization then about security (as we will quickly see in the next paragraph).

Note, that while the MDX expressions for dimension security were evaluated at the previous step, the dimension security itself wasn’t applied yet. Therefore expressions for dimension security default members are still evaluated in the unsecured context.

**Dimension security is applied to all attributes**

Now it is time to apply dimension security to all attributes. This means that the evaluated allowed and denied sets in every attribute and every active role are applied to form virtual bitmask over the attribute members. It is bitmask in a sense that it is a data structure which tells for every attribute member whether it is secured or not. It is virtual, because the physical implementation is not necessarily a bitmap, many times it is more sophisticated data structure, however, it is guaranteed to never require more memory then single bit per attribute member. Usually it requires much less memory then that. Merging of active roles is simply a virtual OR operation between these virtual bitmaps, and it is very efficient. Merging security implied default members is different, because at the end there could be only one default member, therefore if there is a conflict between the roles in this respect, one of them overwrites the others. It is not possible to control which default member will win. Process of merging active roles has other interesting rules about how visual totals settings are merged etc.

**Default members are adjusted**

It is possible to set definitions in such a way that DDL defined default member or even dimension security defined default member ends up to be secured one. Obviously this would be a security hole, therefore after dimension security is applied, AS goes over all the default members and makes sure that they are all allowed. If previously defined default member is not allowed, it is changed using similar rules as in system determined default members.

**Dimension security visual totals are applied**

Dimension security visual totals now are applied to the current context, therefore all the calculations which will be done from that point on will be done with visual totals on the attributes defined in dimension security

**MDX Script is executed**

This is obviously most important step, where all the calculations are created etc. Since discussion about MDX Scripts can easily occupy few more blog articles, or even a book, we shall not say anything more here.

**KPI driven calculated measures are created**

KPIs are one of the most publicized features in AS2005, and they are very user appealing. Yet, their implementation is very simple and straightforward. When the user defines KPI object properties such as KPI value, KPI goal, KPI trend etc, the user can specify the MDX expressions for these. What happens behind the scenes is that AS creates hidden calculated measures for each one of these properties and assign the MDX expression specified in the property to the calculated measure. Later, when user queries KPIs, the KPI browser generates queries using MDX functions KPIValue, KPIGoal, KPITrend etc, which return these hidden calculated measures. Now, we are at the step when these hidden calculated measures are created. As you noticed, this step happens after MDX Script was executed. One interesting consequence of it is that the calculated measures created at this step will be executed **after** all other calculations in the MDX Script. (Or to put it in AS2000 terms, they will have higher solve order and/or pass). Is it a problem ? It could be. Let’s suppose that our MDX Script looks like following:

```
CALCULATE;
CREATE Account.Variance = (Account.Budget – Account.Actual)/Account.Actual;
```

I.e. we want to compute percentage how far budget deviated from the actuals. Now, let’s also suppose that we have KPI called Profit, which will have the following simple expression for its value

```
Measures.Sales – Measures.Cost
```

There will be hidden calculated measure called Profit_Value created behind the scenes, and when the user will want to see the variance of the Profit, he will navigate to the intersection of Variance and Profit_Value calculated members – and since Profit_Value is executed after Variance, the user will get difference of ratios instead of ratio of differences ! So how this problem can be solved. Actually, it can be solved very easily if we know one additional piece of information. KPI trigger creation of hidden calculated measures **only** if the MDX expression for the KPI property is not a simple reference to some measure (either calculated or physical). However, if the expression is a simple reference, such as [Measures].[Sales], then no hidden calculated measure will be created, and KPIValue, KPIGoal, KPITrend etc functions will simply return that measure. Therefore, one can (perhaps even should) create all the calculations in the MDX Script (where they really belong in the first place), and resolve all the precedence rules there using power of MDX Scripts. Therefore in our example the MDX Script would be rewritten as following:

```
CALCULATE;
CREATE HIDDEN Profit = Measures.Sales – Measures.Cost;
CREATE Account.Variance = (Account.Budget – Account.Actual)/Account.Actual;
```

And define the expression for the KPI Profit value simply as [Measures].[Profit] (there is no problem with KPIs having same names as calculated members – they belong to different namespaces). Since calculated measure Profit was defined in the MDX Script before the calculation for Variance, it will also be executed before, and therefore the results will start to make sense.

**Actions are added**

Actions are really noop as far as calculations or current context are concerned. All the MDX expressions used in actions are evaluated dynamically upon invocation of MDSCHEMA_ACTIONS schema rowset.

**Cell security is applied**

Unlike dimension security, cell security is applied **after** the MDX Script was executed. Therefore all the static calculations (such as named sets and calculation SCOPE subcubes) were resolved without taking cell security into account. Of course, all the dynamic expressions (i.e. everything at the right hand side of the assignment operator – expressions of calculated members, custom member formulas etc) will be executed using cell security. Cell security is applied by applying virtual OR operator on top of cell security boolean expressions in all active roles.

**Perspective measures restrictions are applying**

We are close to the end now. The last piece deals with perspectives. Perspectives are really almost the same as the cube. It is mostly about hiding some objects, i.e. MDSCHEMA_DIMENSIONS, MDSCHEMA_HIERARCHIES, MDSCHEMA_MEASURES, MDSCHEMA_SETS etc return less rows. But the MDX is not affected by these changes (almost!). However, there is one important difference, and it deals with how measures (but not calculated members !!!) are hidden. When MEASURES.MEMBERS is used as axis expression, then only the measures and calculated measures included in the perspective are included in the set. But if same is used deeper inside expression for calculation, for example defining calculated member which does MEASURES.MEMBERS.COUNT, then the number which will be returned will count all the measures, including the hidden ones. Such behavior should sound familiar to the people who worked with MDX subselects and CREATE SUBCUBE. And indeed, the way perspective restrictions on measures are implemented is doing internal

```
CREATE SUBCUBE PerspectiveName FROM
(SELECT PerspectiveMeasures ON 0 FROM CubeName)
```

This is pseudocode, because in AS2005 CREATE SUBCUBE cannot change the name of the cube on which it operates, but perspectives obviously have different name from the cube

**Default measure is adjusted to the perspective**

Perspectives, of course, can overwrite default measures, since they may exclude the cube default measure. And even if default measure for perspective is not explicitly specified, it still may change. Just like with any other subselect and CREATE SUBCUBE statement, after it is done, the default members are adjusted to fit into the space defined by the subcube. Since for perspectives the subcube restriction is on measures only, the default measure is adjusted.

---

## Inside OLAP Engine: Cache Prefetching

_Published 2006-01-05 16:02 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/01/05/inside-olap-engine-cache-prefetching.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/01/05/inside-olap-engine-cache-prefetching.aspx))_

_I am writing a whitepaper about Analysis Services 2005 Cache Manager, and it gets longer and longer. I already spent few days on it, and I am still not even halfway done. So I decided to publish an excerpt from this whitepaper (chapter 2.1.5) and gauge whether I am getting it at the right technical level or whether I am going too deep or too shallow. The timely comments will be appreciated._

As we learned by now, the FE query optimizer decomposes the MDX query into multiple single granularity subcubes. Depending on which cell or group of cells are being computed at the moment, FE will choose the appropriate subcube to send request for data to SE. However, since the query optimizer has the global picture of the entire query, it can tell which cells will be requested in the future. This knowledge is used by the Cache Manager to reorder the subcube requests in order to take advantage of datacache filtering and aggregation described in the previous chapter. This is called _cache prefetching_ Cache prefetching is best illustrated by example. Let’s consider the following MDX query:

```
SELECT Descendants(USA, City, SELF_AND_BEFORE) ON 0 FROM Sales
```

I.e. this query asks for USA, all the states in USA and all the cities in USA. If we were to send requests in the order in which cells appear in the query result, then the first request will be for USA only – since there is nothing in the cache that can satisfy it, it will go to the storage (MOLAP or ROLAP). Next, there will be states in USA, and again cache cannot satisfy it, so again it will go to the storage. And at the end it has to get all the cities in USA, which again will miss the cache and hit the storage. Essentially, the pattern of cache/data access here looks the same as for the following three single grain queries:

```
SELECT Customers.USA ON 0 FROM Sales
SELECT Descendants(Customers.USA, Customers.[State Province], SELF) ON 0 FROM Sales
SELECT Descendants(Customers.USA, Customers.[City], SELF) ON 0 FROM Sales
```

It is very useful to be able to trace cache access patterns, and it is possible to do with Profiler. Below is a screenshot of the Profiler after executing the above three queries: [Image: image](http://www.mosha.com/msolap/images/noprefetch_profiler.png)

The interesting event to watch here is "Query Subcube" – this event is generated every time FE needs to interact with SE. The TextData column contains the bitmap which represents subcube granularity (remember – FE/SE interface happens through single grain subcube). When the bit is 1 – it means that corresponding attribute has granularity, and when the bit is 0 – it means that corresponding attribute doesn’t have granularity. The order of attributes corresponds to the order of dimensions and attributes inside measure group. In our simple cube – there are only 5 attributes in the order Country, [State Province], City, Customer and Gender. The EventSubclass column tells us whether or not we hit the cache. Now, when we execute

```
SELECT Customers.USA ON 0 FROM Sales
```

The subcube granularity is 10000 – i.e. we only have granularity on countries and nothing else. There is nothing else in the cache, so obviously we don’t hit it. Next query

```
SELECT Descendants(Customers.USA, Customers.[State Province], SELF) ON 0 FROM Sales
```

Has granularity on both country and state – therefore subcube grain is 11000, but we still miss the cache. Finally, the last query

```
SELECT Descendants(Customers.USA, Customers.[City], SELF) ON 0 FROM Sales
```

Has grain on all three attributes – country, state and city – 11100, and we miss the cache again, because cities cannot be derived from states or country. So total 3 cache misses and 0 cache hits.

However, our original query contained all three levels of the hierarchy, and the query optimizer knows that three SE subcube requests will have to happen to fully satisfy the entire query. Therefore it decides to reorder the requests to take advantage of the cache system. Let’s take a look at Profiler screenshot for this query [Image: image](http://www.mosha.com/msolap/images/prefetch_profiler.png)

Here we see cache prefetching in action. First "Query Subcube" don’t go for country granularity, even though USA is the first cell in the query result. Cache Manager inserts request to the country,state,city granularity instead – 11100. This first request misses the cache (the cube was reprocessed to force cache cleanup). Obviously, we need to go to storage at least once. However, all the subsequent requests for 10000 and 11000 are going to benefit, since they can be aggregated from cache of 11100 – and we see that EvenSubcube value for them shows that indeed cache was hit.

Watching Profiler carefully, can often reveal important information about cache behavior and therefore about query performance.

---

## Inside OLAP Engine: SE cache sharing

_Published 2006-01-12 01:16 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/01/12/inside-olap-engine-se-cache-sharing.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/01/12/inside-olap-engine-se-cache-sharing.aspx))_

_After publishing the [excerpt](#inside-olap-engine-cache-prefetching) from my upcoming whitepaper on AS caching, I received a lot of feedback, both in blog comments and in email. I want to thank everybody who took time to read and assess that piece. Honestly, I was a little bit afraid, because I know that I have tendency to overcomplicate and confuse people when I explain something, but so far the feedback indicated that the technical level was OK, and everybody felt comfortable with the content. Several people asked if they can get preview access to the whitepaper. I, of course, would've done it, but the biggest and most important part of it - namely how to write cache friendly calculations - is not yet written. Everything else is an interesting knowledge, but that part are concrete steps that people can do in order to improve performance by writing their calculations in such a way that they take most benefit of the caching system. While I have a good idea about what I should put there, it is somewhat more difficult material, and I struggle with writing it up. However, I thought that I could share another excerpt here. It seems that readers of my blog are hardcode AS users, and releasing pieces in the blog would be mutually beneficial - readers may find this material useful and I will get free peer review. So in a sense, publishing this staff in the blog is my public "Beta" of the selected material from the whitepaper. This week I decided to publish portion about SE cache sharing. One more note before I start. Some people expressed hope that the acronyms and special terms that are used in the excerpts to be explained. And indeed, the whitepaper will explain all of them. For the purpose of this (and previous piece), SE means Storage Engine - component that deals with processed raw data before calculations apply. FE means Formula Engine - component which deals with all the calculations._

**3. Cache sharing**

Sharing the caches across multiple users is one of the most obvious benefits with doing all the computations centrally on the server. If first user has to wait for the data in his report to be computed, all the other users who open same or similar reports will experience much faster report load times. However, it is not always safe to share the caches across users, especially in the presence of security. In this chapter we will carefully review the conditions under which caches can and cannot be shared.

**3.1 SE caches sharing**

The rule for SE caches sharing is very simple: SE caches are **always** shared across all the users. This seems to be good to be true, but it is actually true! We will show how it is possible to deal with security and still share the cache. First of all, cell security is not applicable to SE, since it is done as post operation – i.e. SE caches may contain cells which are cell secured, but if such cells are needed by MDX expression, they will be marked as errors. (For more details about order of operations in the cube see my other article ["Default members, MDX Scripts, Security, KPIs and Perspectives"](#default-members-mdx-scripts-security-kpis-and-perspectives)). To understand how SE can handle shared caches in the presence of non trivial dimension security, we need to consider two impacts of dimension security:

- Restricting the secured members
- Applying visual totals

**3.1.1 SE caches and restricting secured members**

This part is fairly simple. It is similar to the way that datacache filtering (described in 2.1.2) works. The request to the datacache registry ignores dimension security restrictions, but then the attribute filtering is applied to the result datacache.

**3.1.2 SE caches and dimension security visual totals**

Making SE caching to account for dimension security visual totals is a little bit more complex. Indeed, it seems almost impossible to share caches, when for the same cell some users should see one value and other users see another value. Yet it is possible – and we are going to see how. But since it is somewhat tricky, it is best to illustrate this by example and doing some more tracing in profiler. We will again use stripped down version of Foodmart, with Sales cube containing only Customer dimension. There is one role with AttributePermission set on [State Province] attribute, allowing only WA and CA states, i.e. AllowedSet = { [Customer].[State Province].[WA], [Customer].[State Province].[CA] }, and we will enable VisualTotals=true on it. Now, we would send the following query

```
SELECT [Customer].[Country].[USA] ON 0 from Sales
```

First, we send it from the Administrator account, such that no security applies to it, and we get the real total for USA, and second time we will send it from the account which is member of the restricted role, and therefore it will have visual total value for USA (i.e. total of WA and CA only). We are still most interested in the Query Subcube event, but to get the information which demonstrates visual totals handling, we will need to use another variant of that event called Query Subcube Verbose. Here is how the picture looks in profiler for it:

[Image: image](http://www.mosha.com/msolap/images/secache_dimsecvt.png)

The information in Query Subcube Verbose event is a superset of what is available in Query Subcube event, but requires more skills to understand. We will limit discussion here only to the forms which are applicable for this discussion. First query (from connection 9) is query by Administrator. The interesting information is from dimension Customer of course. Unlike with Query Subcube event we don’t see bitmap of granularities but rather some symbolic representation of both **slices and granularities.** The string "2 0 0 0 0" shows slices on every attribute. Number 2 is internal **data id** corresponding to USA (in fact when we look into individual attributes later, it translates data ids and shows [Country]:[USA]). Data id is really internal thing, and should not be attributed any special meaning. You can even get data ids of attribute members using MDX function DataId, but this is internal undocumented function, so again, you cannot really rely on it. What is important here is that Country has slice of USA, and all other attributes don’t have neither slice nor granularity. If some attribute had granularity, but not a slice, then it would show as \* instead of 0. For example

```
SELECT [Customer].[Customers].USA.Children ON 0 FROM Sales
```

Will show "2 \* 0 0 0" to represent that [State Province] attribute has granularity, but no slice. If the slice is not a single member but set of members, it will show in Query Subcube Verbose event as +, and it is not possible to see the members of the set. For example

```
SELECT { [Customer].[City].[Redmond], [Customer].[City].[Seattle] } ON 0 FROM Sales
```

Will show "0 0 + 0 0" to indicate that City attribute has granularity and slice contains a set (the set of {Redmond, Seattle} that is).

Now let’s go back to our Administrator query. It gives "2 0 0 0 0" for the subcube, and it says that this wasn’t answered from the cache, since the cache was initially empty. Now we connect as a user of the restricted role (for example we can do it by specifying connection string parameter "EffectiveUserName=REDMOND\\billg" to emulate Bill Gates – and, of course, only server administrator can do it). The query is the same, but let’s look more carefully into what we get for the subcube. It says "2 – 0 0 0". This is pretty interesting. We see that the only difference from the Administrator query is that [State Province] attribute has "-" sign instead of 0. In the AS jargon, "-" means **slice below granularity**. Let’s explain slowly what it means. First for the "below granularity" part. Obviously, in our query we don’t have granularity on [State Province]. This can be easily verified by looking at the bitmap in Query Subcube event too. However, even though we don’t have granularity, this attribute has a slice. The slice comes from the dimension security definitions – it is { WA, CA } set. Therefore we end up with slice without granularity. Having slice in the subcube causes data to be filtered, and not having granularity causes data to be aggregated. Therefore we end up with value for USA which is sum of only WA and CA – exactly what we need for visual totals functionality. Note, that this request too wasn’t served from cache. And this is right – we get different data, and this data couldn’t have been derived from the real total of USA, therefore we needed to go to the storage. And the way cache system knows to distinguish between real total for USA and visual total for USA is by comparing the slice on [State Province] attribute. Of course, there could be different slices on this attribute for different roles. All of them will show as "-" in the profiler, but internally AS knows how to distinguish between them. The concept of slice below granularity is an important one for AS. It is used not just for dimension security visual totals, but also for features such as subselects, sets in WHERE clause, multiselect over distinct count, many-to-many dimensions and semiadditive measures and for other features too. We will talk about this more in the chapter about cache lifetime. However, we need to emphasize again, that such datacaches are inserted into datacache registry and are shared across all users. As a proof, we can now start another Administrator session, and send the following query

```
SELECT [Customer].[Country].[USA] ON 0 FROM
(SELECT { [Customer].[State Province].[WA], [Customer].[State Province].[CA] } ON 0 FROM Sales)
```

We will see the following in the trace:

[Image: image](http://www.mosha.com/msolap/images/secache_subselectvt.png)

I.e. this query also generated slice below granularity subcube "2 – 0 0 0", but this time it was found in cache, because it was previously requested by dimension security visual totals and cached.

The conclusion is that when calculations are not involved and there is only SE data to worry about – the data will be shared across all users unconditionally. This is great news since it has very significant performance impact in heavy multiuser setups.

When there are calculations, the picture is more complicated and calculation designer has implicit control over how wide the caches will be shared. We are going to dive into details in the next chapter about FE cache sharing, as well as in the section about cache lifetime.

---

## Local cubes password protection

_Published 2006-03-08 01:01_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/03/08/local-cubes-password-protection.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/03/08/local-cubes-password-protection.aspx))_

Analysis Services security model was already considered as best among OLAP servers by [OLAP Report](http://www.olapreport.com). Analysis Services 2005 introduced even more security features. But usually we talk about server specific security features, such as fine grain administration permissions, transposrt encryption, stored procedures sandboxes and impersonation modes, default Negotiate SSPI for authentication etc. However, none of these features really apply to the local cubes. Indeed, while it is possible to create local cube with roles and dimension and cell permissions in it - they don't mean anything, because anybody who has access to the local cube is in reality administrator, since he has physical access to all the data. So the only method of protection for local cube files - is the ability to protect the entire file with password - the method successfully employed by Office for many years. This has been long standing feature request by users since OLAP Services 7.0 introduces local cubes, and Analysis Services 2005 supports it. The way this feature is implemented, is, of course, through the connection string property ! However, for the reasons that I don't want to get into right now, the standard OLEDB property "Password" is not used for that purpose (it is used for transport authentication, either HTTP Basic or TCP/IP Integrated), but a new connection string property "Encryption Password".should be used instead.Whenever this property is used on the connection to the local cube, it is encrypted and decrypted using the symmetric key derived from the password. The exact steps are outlined below

1\. The local cube must be created with password to begin with. It is not possible to password protect/encrypt existing local cube. It is not possible to change the password on the encrypted file either. The easiest way to create password protected local cube file is to simply open ADOMD.NET or OLEDB connection to the new local cube file with the connection string as "Data Source=c:\\temp\\SalesEncrypted.cub;Encryption Password=abrakadabra"

2\. The old BNF based synatx of "CREATE GLOBAL CUBE" doesn't support parameter for the password, therefore password protected local cubes must be populated using XML based DDL. This is good idea anyway, since the same XML can be used for both server and local cube files, and it exposes much more features then CREATE GLOBAL CUBE does. Typically the user will send statement to create the UDM inside local cube file, and then statement to process it. The exact XML for is easiest to get from SQL Server Management studio by scripting existing cube as "CREATE..." into new XMLA query window.

3\. Every time the user wants to open the password protected local cube file, he must add "Encryption Password=abrakadabra" to the connection string. While most of the client tools allow to modify connection string - this method is not very user friendly. And for tools such as Excel, it is not really possible to specify additional connection string parameters on connect. Needless to say, that storing connection string with password in it inside connection file such as .odc or .oqy is not secure at all. I hope, however, that the client tools vendors will take a lead and change their UI for connecting to the cube to allow users to specify encryption password. I know that all the leading ISVs are reading my blog - so you can consider it as call to action :)

---

## Ranking in MDX

_Published 2006-03-14 03:23 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/03/14/ranking-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/03/14/ranking-in-mdx.aspx))_

Well, apparently I am one of the industry influencers ! At least this is what Kimball Group thinks, because they sent me their just published "The Microsoft Data Warehouse Toolkit: With SQL Server 2005 and the Microsoft Business Intelligence Toolset" book by Joy Mundy and Warren Thornthwaite. According to the message, they have sent it to industry influencers so we can voice our opinions, and, well, influence the industry. I started to go through the book, and it looks like another classic from Kimball Group, something that every DBA who does BI on Microsoft platform has to read. This post is not a book review, since I didn’t have a chance to read it deeper. However, one thing caught my attention, and I thought that the issue is common enough to write an article about it. At page 402, where authors talk about building BI applications, there is a MDX expression for calculated member to compute Employee ranks based on their sales. With some minor modifications, the expression looks like following

```
RANK(
  [Employee].[Employee].CurrentMember
 ,ORDER(
    [Employee].[Employee].[Employee].MEMBERS
   ,[Measures].[Reseller Sales Amount]
   ,BDESC))
```

It is not uncommon to see people implementing Rank using such construct, i.e. Rank over Order. Unfortunately, this construct has severe performance problem. Due to dynamic nature of the expression, it requires that the ordering of all employees should be done for every single cell where the calculated member is evaluated. Let’s try to rank all of our employees using this formula:

```
WITH MEMBER [Measures].[Employee Rank] AS
 RANK([Employee].[Employee].CurrentMember, ORDER([Employee].[Employee].[Employee].MEMBERS, [Measures].[Reseller Sales Amount], BDESC))
SELECT
[Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS on 1
FROM [Adventure Works]
```

It takes about 1 minute and 20 seconds on my machine to finish this query, which is way too long. Let’s try to analyze the complexity of the involved computations. We will denote the cardinality of Employee attribute as _n_. Since we do ordering over all employees, it will take _O(n\*log(n))_ and since we are doing it for every single employee, the resulting complexity will be _O(n<sup>2</sup>\*log(n))_. So let’s try to improve on it. It seems first, that the root of the inefficiency is in the fact that we are doing full sorting, when we only need to find a position of one tuple (employee) in the would be ordered set. Of course, it is possible to implement this operation linearly – by simply scanning the set, and counting the number of elements that were smaller then ours. This looks like a perfect job for the stored procedure. I have already written how MDX can be extended with stored procedures using Server ADOMD.NET when I discussed stored procedures returning sets [here](#random-sampling-of-mdx-set-using-stored-procedures-with-server-adomdnet), so now we have even more practical example – use stored procedure for calculated members.

Below is the sample implementation of the above mentioned algorithm

```
using Microsoft.AnalysisServices.AdomdServer;

namespace MRank
{
    public class MRank
    {
        public int Rank(Tuple tuple, Set set, Expression exp)
        {
            int rank = 1;
            double valTuple = (double)exp.Calculate(tuple);
            foreach (Tuple t in set.Tuples)
            {
                double valCurrent = (double)exp.Calculate(t);
                if (valCurrent < valTuple)
                    rank++;
            }

            return rank;
        }
    }
}
```

Now we will register this assembly in the database, and send the following query:

```
WITH MEMBER [Measures].[Employee Rank] as
  mrank.mrank.mrank.[rank](
   [Employee].[Employee].CurrentMember, [Employee].[Employee].[Employee].MEMBERS, -[Measures].[Reseller Sales Amount])
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
FROM [Adventure Works]
```

This query returns in less then 20 seconds, which is 4 times faster then before, but still looks too high. Probably we are running into overhead of stored procedures, since it has to go through managed-native transition, and not just for every invocation of stored procedures, but every time ADOMD.NET calls into server, i.e. on methods such as Expression.Calculate. Luckily, Analysis Services 2005 provides native override of MDX function Rank with 3 parameters, where the third parameter is the expression by which tuple should be ranked, and it implements linear algorithm similar to the one in the stored procedure we just developed. So now we can rewrite our query as

```
WITH MEMBER [Measures].[Employee Rank] AS
RANK([Employee].[Employee].CurrentMember, [Employee].[Employee].[Employee].MEMBERS, -[Measures].[Reseller Sales Amount])
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
FROM [Adventure Works]
```

This query now returns in about 6 seconds, which is still faster then before. Let’s do complexity analysis again. For every employee we scan all the employees, so we get _O(n<sup>2</sup>)_ which is better then previous result of _O(n<sup>2</sup>\*log(n))_. There are few things to notice here:

- First, the expression of Rank was -[Measures].[Reseller Sales Amount]. The reason we needed to prefix the Reseller Sales Amount measure with unary minus, was because we wanted ranking in descending order, i.e. from higher to lower, and since we were counting the tuples which had smaller value – this would produce ranking in ascending order, therefore we had to flip the expression. Those who read my whitepaper about AS caching, might remember, that since AS doesn’t cache subexpressions, but only full coordinates, using such subexpression in Rank might hurt performance, but actually here it doesn’t, because unary minus is such a trivial operation.
- Second, perhaps more importantly, our last two queries produced different results from the first query on employees which had exactly same Sales. This is most evident on employees who sold nothing, so their Reseller Sales Amount was NULL. In Rank(Order()) case, such employees were ranked according to their position in the attribute hierarchy, since Order in MDX is deterministic function, and it preserves the original set order when keys are equal. However, Rank with expression, simply counts number of tuples with lesser value, therefore employees with equal values get equal rank. In reality, it usually doesn’t matter which way to go, and it is possible to develop another stored procedure which will take two expressions instead of one, and the second expression will be used when values of first expression are equal.

But probably the most important issue here is that the query still feels too slow at 6 seconds. We would expect this query to return instantaneously. And indeed, there is a query plan which would make it to be instantaneous. It is quite simple actually. Let’s sort the employees first, and then build a hash index to look up employee’s position in the sorted list. The way to express this query plan in MDX, is to create a named set. Named sets in MDX are always static, i.e. they are evaluated in the context in which they were defined (note that static doesn’t mean materialized, for example CrossJoin can be perfectly static, but it is never materialized). And the hash index is built on top of the static set. Therefore our query will become now:

```
WITH
SET OrderedEmployees AS ORDER([Employee].[Employee].[Employee].members, [Measures].[Reseller Sales Amount], BDESC)
MEMBER [Measures].[Employee Rank] AS RANK([Employee].[Employee].CurrentMember, OrderedEmployees)
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
from [Adventure Works]
```

This query indeed executes instantly, and since the sorting is done only once, and then followed by one linear scan, the complexity ends up being just _O(log(n))_.

There is one additional question left here. It is not always possible to define such a named set, and since this last query is actually equivalent to the first query (as taken from the book), then why isn’t query optimizer chooses query plan for the original query to be identical to the one in the last query. The answer is that in the general case Rank(Order()) is not equivalent to the Rank over static ordered set, precisely because in the first case the Order is dynamic and might return different results for different cells. However, in our example, and quite often in practice, the inner Order sets is what AS query optimizer calls “context independent”, i.e. it always produces the same result for every employee. AS query optimizer has many places where it can deduct that subexpressions are context independent and compute them only once. Unfortunately, this isn’t the case yet for Rank(Order()) constructs, but since the infrastructure is there, we can hope that future versions of AS will implement this optimization, and then this article will become obsolete :)

**Update:** I just found out that the Chapter 6 "Sorting and Ranking in MDX" from the new MDX Solutions 2nd Edition book was put online by Wiley (probably for promotional reasons). It contains really good complimentary information to this article, so if you found the article useful, I recommend to read the chapter as well: [http://media.wiley.com/product_data/excerpt/80/04717480/0471748080.pdf](http://media.wiley.com/product_data/excerpt/80/04717480/0471748080.pdf)

---

## How to work with Dimension Leaves

_Published 2006-04-29 13:56 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/04/29/how-to-work-with-dimension-leaves.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/04/29/how-to-work-with-dimension-leaves.aspx))_

Dimension leaves is one of the fundamental concepts in OLAP. Dimension leaves are used in variety of situations – from defining calculations on the leaves to aggregate up, and to different UI icons for leaves vs. non-leaves. But while it may seem that this concept is simple, it is actually more complicated. Most of the confusion comes from the fact, that there are two distinct concepts, both of which are commonly called leaves:

- Hierarchy leaves
- Measure group leaves

In this article we will explain the differences between the two and discuss the Analysis Services and MDX support for both of these concepts.

**Hierarchy Leaves**

Hierarchy leaves refer to the hierarchy members which don’t have visible children. It is important to recognize hierarchy leaves in UI, to give the user indication that such member cannot be drilled down further.

**Measure group Leaves**

Measure group leaves (also called sometimes fact leaves, fact granularity etc) refer to the measure group granularity, i.e. the lowest level at which data is loaded into the partitions. It is important to recognize measure group leaves for non-allocated writeback (because it can only done at leaves), for calculations such as currency conversion which need to modify the data at the lowest granularity etc.

Sometimes (in simple cubes and dimensions), the same member can seen as both hierarchy leaf and measure group leaf. However, there are important differences which are summarized in the following table:

| Feature | Measure group leaves | Hierarchy Leaves |
|---|---|---|
| Defined on | Attribute | Hierarchy |
| Current measure | Affects | Doesn’t affect |
| Multiple hierarchies | Doesn’t affect | Affects |
| Dimension security | Doesn’t affect | Affects |
| Hidden members | Doesn’t affect | Affects |
| Unbalanced hierarchies | Doesn’t affect | Affects |

Current measure

Whether or not the attribute member is a measure group leaf depends on the current measure group, which, in turn is determined by the current measure. Therefore, same attribute can be measure group leaf for one measure and non leaf for another measure – depending on the granularity of the respective measure groups.

Multiple hierarchies

Member which is hierarchy leaf in one hierarchy might not be a leaf in another hierarchy, but for the measure group member is either always a leaf or always isn’t.

For example, if we have two hierarchies in the Customer dimension – Country/State/City/Name and Country/State, then WA is not a leaf in the first hierarchy but is a leaf in the second hierarchy.

Dimension security

If all the children of a member are secured, then this member becomes hierarchy leaf in that hierarchy. Dimension security doesn’t affect measure group leaves.

Hidden members

If all the children of a member are hidden, then it becomes hierarchy leaf. Members which can be hidden are UnknownMember, HideMemberIf (when MDX Compatibility Mode is 2) etc. However, it is important to note, that in the SCOPE statement or in the left hand side of assignment, that hidden members are treated as if they were visible.

Unbalanced hierarchies

If the member didn’t have any relating members in the dimension table, then the natural hierarchy will be unbalanced. Such member is hierarchy leaf, but still not measure group leaf.

Other considerations

There are also several related issues such as

\- Parent Child Hierarchies

\- Difference between Data Members and Leaf members

\- Placeholder Members

However, we will not discuss them here, perhaps in another article.

Now let’s look into different MDX functions and other functionality that AS provides to deal with leaves.

**Retrieve hierarchy leaves**

The MDX function to get the hierarchy leaves is Descendants(member,,LEAVES). It can be used to get all the leaves under the current position in the hierarchy by using

Descendants(hierarchy.CurrentMember,,LEAVES)

Or it can be used to get unconditionally all the hierarchy leaves by using

Descendants(hierarchy.Levels(0).Members,,LEAVES)

This form of call to Descendants function uses set as its first argument. This is to account for hierarchies with non aggregatable first level, i.e. when the first level is not ‘All’, but contains multiple members. Note, that while this is indeed the most general form, it will raise an error when used in the SCOPE statement. However, as we will see later, usually we won’t want to use Descendats(,,LEAVES) inside SCOPE anyway.

In simple scenarios Descendants(,,LEAVES) is equivalent to returning the members from the last level of the hierarchy, i.e. hierarchy.Levels.Members(hierarchy.Levels.Count-1), however, unlike this expression, it works correctly for situations like parent child, ragged hierarchies, dimension security, MDX Compatibility Modes etc.

Another important case is Descendats(member, level, LEAVES), which is useful for the parent child hierarchies – it will return the descendants from the specified level, plus all the leaves above this level.

**Checking whether the member is an hierarchy leaf**

There are many ways in which people check whether member is an hierarchy leaf. We will start with the most correct way first, and then look into other way and understand why they are not correct.

From MDX, the best way to check for hierarchy leaf, is simply to call the IsLeaf(member) function. This function is optimized to work in the most efficient way, for example for the non ragged, non parent child hierarchy without dimension security, it will simply check the level of the member, for parent child hierarchy it will check in efficient way for data members etc.

Other methods that I have seen people using are:

member.Children.Count = 0

This practically always returns the same result as IsLeaf(member), after all it literally implements the definition of leaf – the member which doesn’t have visible children. However, it has worse performance then IsLeaf, because it performs more operations – constructs the set of children, takes count of tuples in it etc. It also cannot use the optimizations mentioned above.

IsGeneration(member, 0)

Checking for first (zero’th) generation is much less efficient then IsLeaf

member.Level.Ordinal = member.Hierarchy.Levels.Count-1

As we mentioned above, comparing the level of the current member with total number of levels in the hierarchy will only work correctly for regular, non ragged and non parent child hierarchies without dimension security etc.

Sometimes, it is desirable to know whether the member is hierarchy leaf or not without creating additional calculations for the query. It is useful, when the leaf/no leaf decision is not fed into other calculations, but when it is needed purely for UI purposes to mark all the members on the query result axes. It is not advisable to create special calculated member for that, since, as we know from the caching whitepaper, creating query calculated members prevent calculation caching at the session and cube levels.

To figure out leaf/no leaf without additional calculations, people tried to use the builtin member property DISPLAY_INFO. Indeed, two bytes out of that four byte structure are dedicated to CHILDREN_CARDINALITY. While two bytes is too low to hold the actual number of children for AS2005 (but it was enough for AS2000), it still seems OK, since the only important information here is 0 or non 0. However, OLEDB for OLAP spec states that the CHILDREN_CARDINALITY is only an estimate, and therefore sometimes it won’t be accurate. Unfortunatelly, in the current version of AS2005, it is indeed only an estimate, and sometimes the true leaf will have non zero, and non leaf will have zero. Therefore, application which needs reliable way of checking for leaf, cannot rely on DISPLAY_INFO.

There is also an additional builtin member property CHILDREN_CARDINALITY, which can be specified in the DIMENSION PROPERTIES clause of the axis definition in the MDX SELECT query. However, in the current version of AS2005 it is mostly useless, as it only has values of 1000 or 0, and even there cannot be used to determine whether the member is really leaf or not. We hope, that this member property will be fixed in the future versions.

**Position on measure group leaves**

In AS2000 there was no easy way to get to the granularity of facts in MDX automatically. The writer of MDX was supposed to know which levels were disabled (i.e. excluded from the granularity) and use \<>.MEMBERS on the lowest non-disabled level. The client applications could discover the lowest non-disabled levels for each measure group (or non virtual cube in AS2000 terms) by means of looking at MDSCHEMA_MEASURES schema rowset, which contained comma separated list of lowest non disabled levels in the LEVELS_LIST column. But this was very cumbersome way, which had to be adjusted for parent child and ragged hierarchies, and I don’t know any customer who used this method.

Therefore, in AS2005, we provided easy way to get to the measure group leaves, by the means of **Leaves** function. Leaves function can be used in one of the two forms:

1. Leaves() – positions on the granularity of the measure group by all of the dimensions related to that measure group
2. Leaves(dim) – positions on the granularity of the measure group only in the specified dimension.

Note, that it is really exceptional case, where in MDX you can use dimension. Everywhere else, MDX accepts hierarchy. But since granularities are defined in terms of the attributes rather then hierarchies, using dimension here makes sense.

So what does Leaves function returns ? The answer is that it returns a subcube which can be used inside SCOPE statement or at the left-hand side of the assignment. It does not return a set ! Again, this makes sense, since subcubes are defined in terms of attributes, but sets are defined by hierarchies. This is one of the reasons why Leaves function is not safe to be used in the SELECT statement, or inside named sets or in other MDX expressions. While Analysis Services may convert subcube returned by Leaves function to set (by choosing attribute hierarchies corresponding to the attributes), it is not supported usage.

Another important question which needs to be answered is, since we said that the Leaves function operates on measure group leaves, how does it know which measure group to use ? The answer lies again in the usage of Leaves inside SCOPEs or assignments. Leaves function checks the current SCOPE and looks whether it is constrained to a single measure group (or multiple measure groups, but with exactly same granularity). If the current SCOPE has multiple measure groups with different granularities, Leaves function will raise an error, since it doesn’t know for which measure group should it calculate the granularity. This is another reason why Leaves is not safe to be used in SELECT or in MDX expressions. It may work for simple cubes with single measure group, but it won’t work for more complex cubes.

Below is a typical example of how Leaves function is used (taken from [this article](http://www.mosha.com/msolap/articles/multiplication_perf.htm)):

```
SCOPE [Measures].[Sales];
 SCOPE (Leaves([Date]), [Seller].[Country].[Country]);
  [Measures].[Sales] = [Measures].[Sales]*[Measures].[Rate];
 END SCOPE;
END SCOPE;
```

Note, that by restricting the SCOPE to a single measure, we obviously restricted it to the single measure group.

**Checking whether a member is a measure group leaf**

While positioning on measure group leaves is easy with the Leaves function, checking the measure group leaf is more difficult. One typical scenario when this is needed, is for the applications which support writeback. Since non-allocated writeback in AS is only allowed at measure group granularity, the application would like to check it first, and not allow the user to modify the cell which cannot be modified.

The best way to do that in AS2000 was to use UPDATEABLE cell property. It is a bitmask which tells how the cell can be updated, and if it cannot be updated, then the mask contains all kinds of reasons why not. It could be because one of the cell’s coordinates is calculated member, it can be because the cell is not at measure group granularity, or it can be because there is a cell security on that cell etc.

The important values for checking measure group granularity are

DBPROP_CELL_UPDATE_ENABLED – cell can be updated through IRowsetUpdate, i.e. it is on measure group granularity

DBPROP_CELL_UPDATE_ENABLED_WITH_UPDATE – cell can be updated with UPDATE CUBE statement, i.e. it is above measure group granularity

Unfortunatelly, in AS2005, this cell property always returns DBPROP_CELL_UPDATE_ENABLED. The reason for that is that AS2005 unlike AS2000 supports IRowsetUpdate::Update not just on the leaf cells, since behind the scenes it performs equal allocation over non-leaf cells. However, this also means that the UPDATEABLE cell property cannot be used with AS2005 to determine measure group granularity.

Now, what if the knowledge whether the member (or cell) is a measure group leaf or not is needed inside a calculation ? Frankly, we didn’t think that this would be an interesting scenario, and therefore AS2005 doesn’t have MDX function to check it. Recently, however, we have run into a couple of customers who had such a requirement. In order to solve it, the following workaround can be used:

```
CREATE IsLeafInsideFoo = false;
SCOPE (MeasureGroupMeasures("foo"),Leaves());
    IsLeafInsideFoo = true;
END SCOPE;
```

Basically, this creates a calculated measure, which is False everywhere. Then, the SCOPE positions on the leaves measure group and changes the calculated measure to be True there. Since calculated members are not aggregated up, the values above leaves will stay False. Now, the calculated measure IsLeafInsideFoo can be used to determine whether a member or a cell is at measure group granularity or not.

---

## Member Caption Translations in MDX

_Published 2006-10-07 20:29 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/10/07/member-caption-translations-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/10/07/member-caption-translations-in-mdx.aspx))_

Analysis Services 2005 has strong support for translations. Most of the translation support is about metadata translations, i.e. names of cubes, hierarchies, measures etc. But there is also a way to specify translations for the attribute members. For example, Adventure Works database has French and Spanish translations for Category and Product attributes in the Product dimension. What is the best way to retrieve these localized captions through MDX ? The standard way to do so is through the use of LocaleIdentifier session property. I.e., if we will connect with LocaleIdentifier=3082 (Spanish), and issue the following query

```
SELECT [Product].[Category].MEMBERS ON 0, {} ON 1
FROM [Adventure Works]
```

Then the built-in member property CAPTION for the members on Axis0 will have values of "Bicicleta" for Bikes, "Prenda" for Clothing etc. If we wanted to access the member captions from calculations in MDX then we could've used the following statement

```
WITH MEMBER Measures.CategoryCaption AS
Product.Category.CurrentMember.Member_Caption
SELECT [Product].[Category].MEMBERS ON 0
FROM [Adventure Works]
WHERE Measures.CategoryCaption
```

But we would still only get translations for the locale specified in the LocaleIdentifier property. And while at XMLA level it is considered to be command property (XMLA doesn't have concept of session properties), AS2005 really considers it a session property, i.e. any attempt to issue XMLA command with the value of LocaleIdentifier different from the one at which the XMLA session was established will result in the following error:

```

```

So it seems that we are forced to open new session for every language for which we want to get caption translation. Besides the fact that it seems excessive to create whole new session, there are also caching implications, since the calculations caches cannot be safely shared across multiple locales. Fortunatelly, AS2005 provides a way to access multiple translated captions on the same session. There is a special built-in member property LCID to handle this. However, it cannot be static member property, since there could be many different languages for which translations are needed. So LCID is a dynamic built-in member property, much like KEY is a dynamic member property to support members with composite keys. The word LCID must be concatenated with the desired LocaleID to obtain the instantiation of the property name. This is best illustrated by the example:

```
WITH
MEMBER Measures.CategoryCaption AS Product.Category.CurrentMember.MEMBER_CAPTION
MEMBER Measures.SpanishCategoryCaption AS Product.Category.CurrentMember.Properties("LCID3082")
MEMBER Measures.FrenchCategoryCaption AS Product.Category.CurrentMember.Properties("LCID1036")
SELECT
{ Measures.CategoryCaption, Measures.SpanishCategoryCaption, Measures.FrenchCategoryCaption } ON 0
,[Product].[Category].MEMBERS ON 1
FROM [Adventure Works]
```

As simple as that !

P.S. I am writing and publishing this blog post using[Windows Live Writer](http://ideas.live.com/programpage.aspx?versionid=4372c8c2-b76f-4d44-aea1-9835b61d8dc1). So far it seems like an awesome tool for writing blog entries (with its support for offline mode and very clean HTML generated), let's see how well will it interop with sqljunkies's CommunityServer...

---

## XAML based PivotTable control

_Published 2006-10-08 18:04 · Tags: tools_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/10/08/xaml-based-pivottable-control.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/10/08/xaml-based-pivottable-control.aspx))_

[Some people think](http://cwebbbi.spaces.live.com/blog/cns!7B84B0F2C239489A!841.entry) that "the world doesn't need another OLAP client". I disagree. We are still far away from the intuitive, powerful OLAP client which generates clean and efficient MDX. But it is true that there are [plenty](http://www.mosha.com/msolap/util.htm) of existing clients. What we miss most now are controls embedable in the application, such that developer can just drop this control inside the application, point it to the cube, and don't think about all those tricky UI and MDX issues. For many years, OWC was fitting this role for the thick applications (as opposed to Web apps). OWC had its own set of pluses and minuses, but OWC is [being discontinued](http://blogs.msdn.com/excel/archive/2006/07/17/668544.aspx) now (although OWC11 will be still supported until 2011 and on extended support until 2016). OWC was native Win32 code, implemented as ActiveX control and it used OLEDB for OLAP. It was first developed in 1997, and since then new technologies were born. The major breakthrough in UI technologies is, of course, Avalon, or [Windows Presentation Foundation](http://msdn2.microsoft.com/en-us/netframework/aa663326.aspx) (WPF) as it is officially called. I, therefore, was excited to discover XAML based control called [PivotTable](http://wpf.netfx3.com/files/folders/controls/entry5672.aspx) built with WPF. My Vista machines are in the office, and my laptop is still on Windows XP, but luckily WPF can be installed on Windows XP SP2 by downloading [.NET framework 3.0 RC](http://www.microsoft.com/downloads/details.aspx?familyid=19E21845-F5E3-4387-95FF-66788825C1AF&displaylang=en). I promptly installed it on my machine and downloaded the source code for this [XAML PivotTable control](http://wpf.netfx3.com/files/folders/controls/entry5672.aspx). In order to compile it in VisualStudio I also had to download [Orcas CTP](http://www.microsoft.com/downloads/details.aspx?familyid=935AABF9-D1D0-4FC9-B443-877D8EA6EAB8&displaylang=en) which contains the preview of Visual Designer for WPF (codename [Cider](http://channel9.msdn.com/wiki/default.aspx/Cider.HomePage)). After going through all this hassle I was really looking forward to see how PivotTable control exploited power of WPF. The resulting UI disappointed me somewhat - it is your standard grid with the right pane for metadata. No 3D effects or animations etc. I guess only the gradient shades in the grid were the only indication that it is built with WPF. The MDX generation of this control is pretty bad - for example if you select single measure, it would still put all the measures in the axis, which, especially in the case of Adventure Works, is a big performance hit. But they I browsed through the source code, and realized that this control is just a sample code, which was built by an intern during last summer in Microsoft (the alias of the author is t-tomkm, and "t-" prefix is given to interns in Microsoft). He probably built 10 other samples as well, the intent was not to built the killer OLAP client control, but showcase WPF technologies, and in this case data bindings through ADOMD.NET. Since all the source code is open - hopefully somebody will pick it up and develop into something more real. But even in the current form, it is already usable in some simpler and less demanding applications. [Download it](http://wpf.netfx3.com/files/folders/5672/download.aspx) and judge for yourself. Below is a sample screenshot:

[Image: image](http://www.mosha.com/msolap/images/XAML_PivotTable.png)

---

## MDX: NonEmpty, Exists and evil NonEmptyCrossJoin

_Published 2006-10-09 23:25 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/10/09/mdx-nonempty-exists-and-evil-nonemptycrossjoin.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/10/09/mdx-nonempty-exists-and-evil-nonemptycrossjoin.aspx))_

When NonEmptyCrossJoin was introduced in AS2000 it made a lot of people happy. Indeed, this function seemed to be almost magic. It worked wicked fast and seemed to solve all the performance problems with. While the original intention was to be used in MDX SELECT queries generated by (now discontinued) [English Query](http://msdn.microsoft.com/library/default.asp?url=/library/en-us/eqbol/eqwelcme_4ilq.asp), the function was finding its way as an optimization technique into many scenarios. Here are two typical optimization tips for AS2000

1\. Calculation of last non empty date. Instead of

```
Tail(FILTER(Date.MEMBERS, NOT IsEmpty(Date.CurrentMember)), 1).Item(0).Item(0)
```

in AS2000 we recommended to use

Tail(NonEmptyCrossJoin(Date.MEMBERS), 1).Item(0).Item(0)

2\. Custom aggregation. Instead of

```
SUM(CrossJoin(Descendants(Product.CurrentMember, Product.[Product Name]), Descendants(Customer.CurrentMember, Customer.[Customer Name]))))
```

in AS2000 we recommended to use

```
SUM(NonEmptyCrossJoin(Descendants(Product.CurrentMember, Product.[Product Name]), Descendants(Customer.CurrentMember, Customer.[Customer Name]))
```

and so on. The observed performance improvements were very significant, that some respected MDX experts wrote articles about it -

- [CrossJoin performance article in SQLMag by Russ Whitney](http://www.sqlmag.com/Articles/Index.cfm?ArticleID=26100)
- [MDX Optimization Techniques: Optimizing the CROSSJOIN() Function by William Pearson](http://www.sql-server-performance.com/wp_msas_14.asp)
- [The CrossJoin function: Breaking Bottlenecks by William Pearson](http://www.databasejournal.com/features/mssql/article.php/3468821)

and even though NonEmptyCrossJoin is not in standard MDX, some other OLAP Servers implemented it as well (probably feeling that this function is very important) -

- [NonEmptyCrossJoin optimization in SAS OLAP Server](http://support.sas.com/techsup/unotes/SN/017/017449.html)
- [NonEmptyCrossJoin in Mondrian OLAP Server](http://mondrian.sourceforge.net/api/mondrian/olap/fun/NonEmptyCrossJoinFunDef.html)

This function is often cited in the MDX code snippets on the online forums, newsgroups and blog postings, it is used inside Microsoft own whitepapers and in the books. As an inventor of this function, I should feel proud. But there is a catch. The catch is what does this function sacrifices in order to achieve such a spectacular performance. The way this function is implemented, is it does direct scan of the fact table. This means, that the resulting tuples are included in the final set if and only if there are corresponding records in the fact table. So all the calculations are completely ignored - whether these are calculated members, cell calculations, custom rollups, custom member formulas, unary operators, semiadditive measures etc. So while it is commonly believed that

```
NonEmptyCrossJoin(set) is equivalent to Filter(set AS S, NOT IsEmpty(S.Current))
```

as a matter of fact

```
NonEmptyCrossJoin(set) is really equivalent to Filter(Distinct(StripCalculatedMembers(set)) AS A, NOT IsEmpty(CalculationPassValue(S.Current, 0, ABSOLUTE)))
```

(And I am not even mentioning a fact that the function has such a confusing name, because, obviously NonEmptyCrossJoin(set) is **not** equivalent to NON EMPTY CrossJoin(set) even ignoring the calculations issue, and that the way how NonEmptyCrossJoin works in virtual cubes treats current coordinate in measures dimension differently from the rest of MDX functions etc).

So we had to deal with a lot of cases where people would get incorrect results with NonEmptyCrossJoin, but they wouldn't want to use correct MDX, because it would have worse performance. So in AS2005 we went through NECJ usage patterns, and tried to fix them one by one.

1\. Use inside calculations as optimization through set reduction

The second example at the beginning of this article is representative for this category. We have put logic inside the MDX query optimizer to recognize the cases when the empty cells can be eliminated from the set automatically. So instead of using AS2000 style of formula

```
SUM(NonEmptyCrossJoin(Descendants(Product.CurrentMember, Product.[Product Name]), Descendants(Customer.CurrentMember, Customer.[Customer Name]))
```

in AS2005 it should be written as

```
SUM(Descendants(Product.CurrentMember, Product.[Product Name]) * Descendants(Customer.CurrentMember, Customer.[Customer Name])))
```

(It is somewhat ironic, but the former method, i.e. with NECJ, will in fact work much **slower** in AS2005 if there is more then single cell is requested by the query. The reason is that instead of calling NonEmptyCrossJoin on each and every cell, AS2005 performs so called bulk evaluation over the entire space only once. The bulk evaluation can be done by query optimizer only on certain forms of MDX expressions, and use of NECJ ruins it. Bulk evaluation has multiple other benefits, for example, it realizes that the order of cells for Sum is not important, so it uses Unorder() internally etc. I believe Irina has some explanations about bulk evaluation in chapter 13 of her [book](http://www.amazon.com/Microsoft-Server-2005-Analysis-Services/dp/0672327821)).

Of course, there are even more efficient ways in AS2005 to perform such summation (I have written about them in this [blog post](#performance-of-aggregating-data-from-lower-levels-in-mdx)), but the example is still good.

2\. For computing sets, either on the query axes or inside calculations

The first example at the beginning of the article is representative of this category. If we need to get the set of non empty tuples for the logic of calculation (i.e. to get Last or First Non Empty child). This is the classic scenario where we need to use

FILTER(set AS S, NOT IsEmpty(S.Current))

as we already know, this is not what we would get from NonEmptyCrossJoin - but AS2005 introduced function NonEmpty, which can do exactly the above if used as NonEmpty(set). The NonEmpty function works with the cube, not with fact table, therefore it takes into account all calculations defined in the cube. But NonEmpty doesn't sacrifices performance. It can automatically detect when the space covered by the sets doesn't have any calculations defined on it, and then it goes directly to fact table just like NonEmptyCrossJoin would. Even if there are some coordinates with calculations on them, like calculated members, the NonEmpty function is capable of partitioning the space into subspace covered with calculations and subspace not covered with calculations, and then running different algorithms on each subspace and merging the results together. In short, the NonEmpty function delivers the performance of NonEmptyCrossJoin in the cases when NonEmptyCrossJoin would produce the same results, and it always returns correct results. In some cases, for example for FILTER(set, NOT IsEmpty(Measures.SomeMeasure) OR NOT IsEmpty(Measures.AnotherMeasure)) the query optimizer will automatically convert the expression into NonEmpty(set, {Measures.SomeMeasure, Measures.AnotherMeasure}) - because such use of Filter function is very characteristic of OWC queries. This is one of the reasons why OWC works faster in AS2005 then it did in AS2000.

Another scenario is when the client application would like to get the same results as with NON EMPTY clause. And there are few reasons why NON EMPTY cannot be always used directly. One such reason is when the client application wants to implement windowing on the result of the query, i.e. only show the cells which fit the visible part of the display, and if the user wants to do PageDown or move right - then bring the cells from the shifted window. The accepted technique for implementing it is through use of Cell Range properties - BeginRange and EndRange - the standard XMLA command properties. But in order to compute the range, the cardinality of axes must be known (for more details see OLEDB for OLAP or XMLA specifications). Of course, with it is usually not possible to know the cardinality of axes before executing them. Therefore, one could use CREATE SET statements to create the sets to be later used as axes, but this rules out use of NON EMPTY clause. So here we can use the fact that NonEmpty has two parameters - the set to eliminate empty tuple from and the filterset. So we can use

```
CREATE SET NonEmptyAxis0 AS NonEmpty(Axis0, Axis1*WhereSet)
CREATE SET NonEmptyAxis1 AS NonEmpty(Axis1, Axis0*WhereSet)
```

The sets obtained in NonEmptyAxis0 and NonEmptyAxis1 would be exactly the same as in

```
SELECT NON EMPTY Axis0 ON 0, NON EMPTY Axis1 ON 1 FROM cube WHERE WhereSet
```

Note, that it is tempting to use for the second CREATE SET

```
CREATE SET NonEmptyAxis1 AS NonEmpty(Axis1, NonEmptyAxis0)
```

It seems that since we already reduced Axis0, then using the smaller set as a filter would improve performance. In practice it usually hurts performance significantly. (The reasons lie in the heuristics that NonEmpty uses to get the space coverage and the way bulk evaluation works - both subjects outside of the scope of this article.)

3\. For directly accessing fact table

Finally there are some scenarios where it is desired to bypass all the calculations and work with measure group data in fact table rather then with cube data. Those are not typical OLAP scenarios, where cube is considered as a whole unit, and measure groups are usually hidden from the user. However, in more reporting style scenarios, user is exposed to multiple measure groups as part of data model. For example, Report Builder uses such paradigm. In Report Builder the cube looks like relational schema with dimensions and measure groups showing as tables. In order to access the fact tables of measure groups efficiently, the task that NonEmptyCrossJoin was originally built for, AS2005 offers variation over Exists function. Normally Exists is used to access dimension tables (although it also supports arbitrary complex joins over dimension tables). But if Exists is used with third parameter, which is measure group name, it goes against fact table instead. To that degree, it could be formally defined that

NonEmptyCrossJoin(set1, set2, ..., setN, K) is equivalent to Exists(set1\*...\*setK, set(K+1)\*...\*setN, "measuregroupname")

where "measuregroupname" is the name of the measure group to which the current measure belongs. Unlike Exists to dimension tables, Exists to measure group doesn't support joins - these would have to be done manually, but given the fact that measure group tables are usually much bigger then dimension tables, anyway this is probably something that user doesn't want to do.

The subject of NonEmpty and Exists algorithms is very important, but also not easy to explain in a short blog entry. There are several techniques how to optimize both, especially in the presence of non-trivial calculations. Perhaps we would cover it in more detail one day.

#### See Also

Dave Wickert wrote two good blog entries explaining similar subjects.

- **[The Difference Between NONEMPTY(), NONEMPTYCROSSJOIN(), NON EMPTY BEHAVIOR and NON EMPTY THRESHOLD](http://blogs.msdn.com/bi_systems/articles/162852.aspx)**
- **[Getting NONEMPTYCROSSJOIN() Performance From NON EMPTY](http://blogs.msdn.com/bi_systems/articles/162856.aspx)**

---

## Querying dimensions in MDX

_Published 2006-10-11 17:34 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/10/11/querying-dimensions-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/10/11/querying-dimensions-in-mdx.aspx))_

In this article we will discuss and evaluate different methods Analysis Services 2005 provides for accessing dimension members. Requirements, flexibility and performance tradeoffs will be discussed.

In the OLAP system, the primary object for storing data is the cube. MDX as a language was designed in the first place for accessing cubes. Yet, dimensions are important for accessing data as well. There are plenty of scenarios where dimension rather then cube should be queried

- Hierarchy browser - all client apps have those
- UI for setting more sophisticated filters and/or axes then traditional drill up/down navigation
- Reports and analysis on dimensions (i.e. "how many products weight more then certain threshold", "show all orders placed in last two weeks" etc)
- UI for dimension writeback
- etc

There is an old argument in the OLAP world - whether dimension members (more precisely attribute members) represent metadata or data. From one hand attribute members are really just coordinates in the multidimensional space to navigate to cells which contain the data. And without doubt, members of the Measures dimension are considered to be metadata by everybody. Some OLAP products treat all dimension members as metadata, for example in older versions of Essbase, the cube designer was expected to enter all dimension members by hand in the outline editor (I don't know whether it is true with the Essbase 7 'Ukraine'). If the designer wanted to automatically load prepared list of members from flat file, it had to be done with additional HIS tool, so clearly this scenario was treated as not mainline. Probably this approach works fine with small models typical for financial and planning cubes. But in sales and marketing applications, the cardinality of dimension can easily reach hundreds of thousands up to tens of millions members. This is why Analysis Services treats attribute members as data, which is loaded from the database. Only instead of fact table, dimension members are loaded from dimension table (of course, degenerate dimensions are loaded from fact table as well). Therefore, most of the methods for accessing dimension members are very similar to the accessing cube data, i.e. through MDX.

#### MDSCHEMA_MEMBERS schema rowset

Using schema rowsets to retrieve members pays tribute to the school of thought that dimension members are metadata, since schema rowsets are traditional way (both in SQL and in OLAP) to access metadata. Certainly, XMLA spec clearly thinks so, as it only has two methods - Discover for metadata and Execute for data. While AS offers [MDSHEMA_MEMBERS schema rowset](http://msdn2.microsoft.com/en-us/library/ms126046.aspx), I cannot think of a good reason why would application choose to use it for getting information about the members rather then inertia and, perhaps, some convenience. This method suffers from the following drawbacks:

- Not flexible. The schema rowset format is rigid with fixed number of columns (with exception of dynamic columns for member properties in some scenarios). It is not possible to request less columns, and it is not possible to ask for more - what you get is what you get. The fact that it is not possible to ask for less is also potentially performance problem, because all the columns are present both in XMLA on the wire (but at least there compression can help), and in the memory - whether the schema rowset request is done through OLEDB or ADOMD.NET
- Not flexible again. It is not possible to request arbitrary set of members. The TREE_OP restriction allows a little flexibility, but at the end of the day you can either ask for all members in the hierarchy/level or single member or children of single member or ancestors of single member.
- No windowing support. Unlike MDX resultsets, the rowsets cannot be easily constrained - you are at mercy of set of builtin schema restrictions. I.e. if the result is really big, there is no way to get first 1000 rows, and then next 1000 rows etc. This can be very serious performance problem - imagine what would happen if user accidentally expanded in UI member which has millions of children in that hierarchy
- Limited ability for engine to optimize. Since this is not MDX query, the MDX query optimizer cannot be fully applied (although internally code for MDSCHEMA_MEMBERS tried to hook up into lower level constructs that query optimizer operates with).
- More complicated programming model. This is a subjective one, but personally I would rather deal with single way of accessing all the data then different ways for dimensions and for cubes

#### MDX to dimension cube

Promoting the line of thought that dimension members are data, Analysis Services 2005 automatically exposes every database dimension as **dimension cube**. Such cubes can be detected in [MDSCHEMA_CUBES](http://msdn2.microsoft.com/en-us/library/ms126271.aspx) when the CUBE_SOURCE restriction is set to 2 (DIMENSION) - the default value is 1 (CUBE). The names of the cubes are the names of dimensions prefixed with the $ sign. I.e. for dimension Product there is $Product cube, for Customer there is $Customer cube etc. Dimension cube contains two cube dimensions - the database dimension it was built from and the Measures dimension. There is a single measure with the name of the dimension - but this measure has always value NULL. The only reason this measure is there, is because AS doesn't support cubes without measures, so it creates a fake one, but it doesn't affect performance in any way. Now, since dimension cube is a cube, it can be queried with full power of MDX. Few examples:

_Return first 100 products_

```
SELECT Head([Product].[Product].[Product].Members, 100) ON 0 FROM $Product
```

_Get list of all Road Bikes together with their weights and colors_

We can do this either using DIMENSION PROPERTIES clause of axis specification in SELECT statement

```
SELECT [Product].[Product Categories].[Subcategory].[Road Bikes].Children
  DIMENSION PROPERTIES [Product].[Product Categories].[Product].[Weight], [Product].[Product Categories].[Product].[Color] ON 0
FROM $Product
```

Alternatively, since we have full power of MDX, we could use query calculated measures. The traditional, AS2000 style MDX would look like

```
WITH
  MEMBER Measures.ProductWeight AS [Product].[Product Categories].Properties("Weight")
  MEMBER Measures.ProductColor  AS [Product].[Product Categories].Properties("Color")
SELECT
{ Measures.ProductWeight, Measures.ProductColor } ON 0
,[Product].[Product Categories].[Subcategory].[Road Bikes].Children ON 1
FROM $Product
```

However, as I already [wrote](#mdx-functions-in-analysis-services-2005) in the past, use of .Properties should be avoided as much as possible. Instead, we can take the advantage of the fact that in AS2005 attribute relationships are integrated deep inside MDX. I.e. when coordinate on the related attribute changes, all the relating attributes change automatically as well to reflect it. Therefore, even though Weight and Color attributes are not included in the Product Categories hierarchy, since they relate with Product attribute - when the coordinate on Product changes - so do coordinates on Weight and Color. This is very fundamental feature of UDM - it allows to achieve the claimed goal, that hierarchies in UDM are nothing but navigational paths. It is not important which hierarchy is used to navigate to the cell, what is important is attribute relationships. This feature is called sometimes "strong hierarchies" to allude to the fact that attribute relationships form an invisible grid of imaginary hierarchies which truly define coordinate transformations. With this knowledge, we can rewrite the previous query to become

```
WITH
  MEMBER Measures.ProductWeight AS [Product].[Weight].MEMBER_KEY
  MEMBER Measures.ProductColor  AS [Product].[Color].MEMBER_KEY
SELECT
{ Measures.ProductWeight, Measures.ProductColor } ON 0
,[Product].[Product Categories].[Subcategory].[Road Bikes].Children ON 1
FROM $Product
```

_Produce set of products which weight more then 400 pounds_

```
SELECT Exists([Product].[Product].[Product].MEMBERS, [Product].[Weight].[Weight].[400] : NULL) ON 0
FROM $Product
```

or to get the same list but with weights

```
SELECT CrossJoin([Product].[Product].[Product].MEMBERS, [Product].[Weight].[Weight].[400] : NULL) ON 0
FROM $Product
```

_Get the count of products in certain [category|color|weight|style|etc...]_

Getting count of members on the key attribute is often quite helpful, up to the point that we seriously considered to have the builtin measure inside dimension cube to return this count automatically, but ultimately decided against it, since it was so simple to do it through MDX. Here is an example breaking counts of products by color:

```
WITH MEMBER Measures.ProductCount AS (Existing [Product].[Product].Members).Count
SELECT ProductCount ON 0
,[Product].[Color].Members ON 1
FROM $Product
```

Through this simple query we learn, that there are only 2 Grey products out of 607, but there are 134 Black products. (255 products marked as NA)

So querying the dimension cube through MDX seems to be ideal solution, but it has its own drawbacks:

- Dimension cubes are exposed only to database administrator.
- Dimension cubes expose database dimensions, which could differ from cube dimension because cube dimensions can have different dimension security applied to them in different cubes. Also, cube dimension has a notion of granularity attribute per measure group, which might be important to reflect in UI
- Querying dimension cubes doesn't allow to join multiple dimensions, since dimension cube contains a single database dimension
- The predefined named sets are not available in the dimension cube, since they are defined inside MDX Scripts of the real cubes

#### Querying cube dimension

Techniques for querying the dimension inside context of the cube seem to be very similar to the techniques for querying inside the dimension cube. However, there is an important difference. The straightforward MDX statement like

```
SELECT Product.Category.Members ON 0 FROM [Adventure Works]
```

which would've been fine inside dimension cube, is not so good for accessing dimension members. The reason is that the real cube has real measures, which have real values. Even though the measures are not explicitly mentioned inside the query, the default measure is still set as a current measure coordinate. Therefore the above query fetches not only the required dimension members, but also cell values, which can be very expensive depending on the size of the cube and complexity of calculations within. So we need a way to tell AS not to bring cell values, just the axes. There are several ways of achieving this. One is to work with cell ranges and specify BeginRange and EndRange XMLA command properties in such a way that they define empty range. However, this requires some programming inside the application. It is preferable to do it at the level of MDX statement itself. Most often I've seen people doing something like following:

```
WITH MEMBER Measures.Nothing AS NULL
SELECT Product.Category.Members ON 0 FROM [Adventure Works] WHERE Nothing
```

This works, but it isn't clean solution. Even though all returned cells will have value NULL, this solution still forces query engine to evaluate calculation (although a trivial one) for every member on the axis. When there are a lot of members, this can add up. Then there is an option of eliminating all cell properties but one - cell ordinal, i.e.

```
SELECT Product.Category.Members ON 0 FROM [Adventure Works] CELL PROPERTIES Cell_Ordinal
```

I guess this works, since neither Value nor Formatted_Value properties are ever computed, but I still don't think that this is the cleanest solution, since the cells are still present in the cellset, even though they are completely stripped of content. I prefer different solution. The cells in the resultset are defined at intersection of coordinates on all axes. Therefore, if one of the axes is empty - the intersection is empty - and there are no cells at all ! So the trick is to define one of the axes as empty set, as following:

```
SELECT {} ON 0
,Product.Category.Members ON 1
FROM [Adventure Works]
```

In fact, inspection of queries sent from ADOMD.NET object model on certain member operations reveal that it uses this very method.

#### Search in the dimension

We briefly touched on the access methods for dimension members, but the really interesting discussion is how to form MDX queries to perform sophisticated searches inside attribute members, and do it in the most optimal way. This is a big subject, and I will cover it in the next chapter.

---

## Time calculations in UDM: Parallel Period

_Published 2006-10-25 10:07_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/10/25/time-calculations-in-udm-parallel-period.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/10/25/time-calculations-in-udm-parallel-period.aspx))_

Comparing current data to the data in the same unit (day, month, week) in the previous period (year, quarter, semester) is one of the most fundamental tasks in the OLAP system. In MDX this is usually archived through the ParallelPeriod function. However, the classic approach to ParallelPeriod doesn't work well in UDM where Time dimension has many attributes and hierarchies, and where symmetric hierarchy structure is hard to achieve across Calendar, Fiscal and other hierarchies. Time Intelligence wizard doesn't address all these issues either. In this article we will discuss strategies how to build MDX Script calculations for parallel period to work properly across all attributes and hierarchies.

Most of the existing literature cover use of ParallelPeriod in single hierarchy scenarios, for example

- [ParallelPeriod in BOL](http://msdn2.microsoft.com/en-us/library/ms145500.aspx)
- [MDX Essentials - MDX Time Series Functions, Part III: ParallelPeriod() Function](http://www.databasejournal.com/features/mssql/article.php/10894_3073581_3) - by William Pearson

Even Analysis Services own built-in [Time Intelligence wizard](http://www.sqlmag.com/articles/index.cfm?articleid=46157&) only deals with single hierarchy at a time. But there is also a very well written whitepaper - [A Different Approach to Implementing Time Calculations in SSAS](http://www.obs3.com/A%20Different%20Approach%20to%20Time%20Calculations%20in%20SSAS.pdf) - by David Shroyer, where (among other things) he addresses Year over Year calculation in the Time dimension with multiple hierarchies. I would like to expand this subject further, and both address additional important scenarios (namely when there is partial overall between user hierarchies) which David omits, as well as proposing different approach to writing calculations, which both simplifies the expressions and offers better performance. I want to say upfront, that David had done an excellent job in his paper, and what follows in this article is not a critique, but simply a continuation of his ideas.

First, let's review the scenario and solution proposed by David in his whitepaper. In the scenario, the time dimension has two hierarchies - [Calendar Hierarchy] and [Fiscal Hierarchy]. The special dimension (he calls it "shell dimension") is created - much like the Time Intelligence wizard creates special attribute within Time dimension. (In my opinion it is less confusing to create new attribute within dimension then create new dimension, but it is matter of taste). Then in order to compute the values for the previous year, the following formula is proposed:

```
CREATE MEMBER CURRENTCUBE.[Time Calculations].[Prior Year] AS
  CASE WHEN [Time].[Fiscal Hierarchy].CurrentMember.level.ordinal=0 THEN
    Aggregate(
      (ParallelPeriod([Time].[Calendar Hierarchy].[Year], 1,[Time].[Calendar Hierarchy].CurrentMember)
      * {[Time Calculations].[Current Period]})
    )
  ELSE
    Aggregate(
      (ParallelPeriod([Time].[Fiscal Hierarchy].[Fiscal Year], 1,[Time].[Fiscal Hierarchy].CurrentMember)
      * {[Time Calculations].[Current Period]})
   )
  END
,
VISIBLE = 1;
```

Let's first acknowledge, that the use of Aggregate here is redundant, since it goes over single tuple set. Removing Aggregate, and omitting the default parameters to ParallelPeriod, the formula can be simplified down to

```
CREATE [Time Calculations].[Prior Year] =
  CASE WHEN [Time].[Fiscal Hierarchy].CurrentMember.Level.Ordinal=0 THEN
    (ParallelPeriod([Time].[Calendar Hierarchy].[Year]), [Time Calculations].[Current Period])
  ELSE
    (ParallelPeriod([Time].[Fiscal Hierarchy].[Fiscal Year]),[Time Calculations].[Current Period])
  END
```

Now let's analyze the idea behind this approach. It tries to check whether user browsed by [Fiscal Hierarchy] or by [Calendar Hierarchy]. This is done by looking at whether the current level in [Fiscal Hierarchy] is [All]. This is done through checks on the level ordinals (see my blog about [Comparing Levels in MDX](#comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations) for more details). This approach works in this scenario, but it has some problems:

- It relies on the hierarchies being disjoint. If Time dimension has hierarchies which share some attributes, then it might not be possible to say by which hierarchy user browsed by checking the current level
- It decides which formula to apply based on the hierarchy checks, which is **always** a bad idea in UDM - instead the coordinate checks should be done by attributes
- It uses expensive runtime-dynamic CASE operator for checks instead of static SCOPE'ing which causes serious performance problems (see the last paragraph [here](#comparing-levels-in-mdx-and-condition-vs-scope-in-cell-calculations))
- Assuming that Calendar and Fiscal hierarchies share some attributes - which is almost always a case, for example, in AdventureWorks they share month and date attributes - the formula returns wrong results for the beginning of the year for one of them. The reason is, that if Time dimension starts, say from July 2001 (like in AdventureWorks), then the wrong results will happen for first six month of 2002 in Calendar hierarchy, since there is no 'parallel' month to January 2002 through June 2002. And if Time dimension starts from January - then same problem will happen in the Fiscal hierarchy.

[Image: image](http://www.mosha.com/msolap/images/YQMWD.png)

In order to demonstrate these concepts, we need slightly more complex attribute relationship then what stock AdventureWorks provides. We need something which is informally known as "diamond shape" relationship. I.e. when the graph of relationships is a generic direct acyclic graph rather then more simple case of a tree. The picture on the right is a classic example of diamond shape. Both Week and Month are related to Date, and they both are relating to Year. Yet, there is no one to many relationship between them. So I had to create new attribute in the AdventureWorks Date dimension. In order to reproduce my results - you need to do the same. Below is the list of steps that I followed:

1. In DSV create new calculated column in the Date table
2. Name it CalendarWeek
3. Use the following expression:

   ```
   'Week ' + Cast(WeekNumberOfYear as char(2)) + ' ' + CalendarYear
   ```
4. Create new attribute in the Date dimension, name it [Calendar Week]
5. Set the key for this attribute to a compound key: First key column is DimTime.CalendarYear (WChar), and the second key column is DimTime.WeekNumberOfYear (UnsignedTinyInt)
6. Set the Name to column CalendarWeek created at step 2
7. Set OrderBy property to Key.
8. Set AttributeHierarchyDisplayFolder to Calendar
9. The [Calendar Week] attribute has one attribute relationship defined - to [Calendar Year] attribute
10. Create new hierarchy [Calendar by Weeks] with [Calendar Year] attribute at first level and [Calendar Week] attribute at the second level
11. Set DisplayFolder for [Calendar by Weeks] to Calendar

Step 9 is very important here - that's what completes the diamond shape of relationship. Step 10, on the other hand, seem to be optional. However, in the current version of Analysis Services, it is extremely important. Without creating the natural hierarchy which follows the newly created attribute relationship, the engine won't always pick up that relationship, and the results would be wrong. The fact that this hierarchy needs to be created almost sounds as a bug, but that is the way it is currently implemented. Hopefully future versions will remove dependency on it.

[Image: image](http://www.mosha.com/msolap/images/DateAttributeRelationships.gif)Now we are ready to attack the ParallelPeriod calculations. For simplicity sake, we will move all the formulas from the utility dimension to the Measures dimension, so our calculations will compute previous year for Internet Sales Amount only. It should be a simple exercise to rewrite the calculations to properly work with utility dimension later (and we will pick [Ship Date] role playing dimension as a Time dimension). First thing we should realize, is that ParallelPeriod function does all of its computations within hierarchy, so in order to get correct results, we will need to feed different hierarchies to it depending on what attribute we are positioned on. However, as mentioned above, we are not going to use runtime checks with IIF, instead we will simply scope on the appropriate attributes. In order to decide which attributes we are going to scope on, we have to clearly understand the attribute relationships within the dimension. Attribute relationships play a critical role in understanding how coordinates change within calculations. I strongly recommend reading the "[Attribute Relationships in Analysis Services](http://www.sqlserveranalysisservices.com/OLAPPapers/AttributeRelationships.htm)" whitepaper by Richard Tkachuk. While it explains the coordinate overwrite rules for the calculation expressions, the very same rules apply everywhere else, including the space defined by the SCOPE statement.

Here is a brief summary of the coordinate overwrite rules:

When attribute coordinate is changed explicitly (by calculation expression, by SCOPE etc) then

- Coordinates above it are decoded (i.e. granularity is set on such attributes)
- Coordinates below it are set to All (i.e. granularity is removed from such attributes)
- Coordinates in unrelated attributes are unchanged (i.e. granularity remains the same on such attributes)

(Sometimes these rules referred to as 'Strong Hierarchy' rules, because above/below directions remind us levels in the imaginary hierarchy).

So in order to understand how one attribute will affect others, let's draw the lattice of attribute relationship for the [Ship Date] dimension in AdventureWorks cube. The picture on the right shows the subset of the relationship lattice (there are more attributes in this dimension, but for the time being we are not interested in them). We are ready now to start writing the appropriate MDX Script. First, we will create new calculated measure [Prior Year Internet Sales Amount]

```
CREATE [Prior Year Internet Sales Amount];
```

Now we can start defining calculations for it. Let's start from the formula which will work correctly for Fiscal attributes. Obviously, the expression itself should be [Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year])), but where to apply it ? We want it to apply for Fiscal Year, Fiscal Semester and Fiscal Quarter attributes, so it seems logical to set it on Fiscal Quarter attribute, and make it propagate on all of the attribute above. But we also note, that since dimension table in AdventureWorks is really built to fit the Fiscal calendar, i.e. it starts from July 1st as opposed to January 1st, we can and should include Month Name and Date attributes as well to be covered by this formula. So we will start from the Date attribute. Therefore the first assignment inside MDX Script would be

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Date].MEMBERS)
  = ([Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year]));
```

However, you may object to this by noticing, that since Date is the key of [Ship Date] dimension, ultimately all other attribute are relating to it, therefore our first assignment will in fact cover all the attributes in the dimension, including the attributes where we don't want the expression to apply. And since we scope both on All Dates as well as on [Date] attribute members - we define mixed granularity which covers the entire dimension. It's OK, since we are going to overwrite the expression for this calculated member at coordinates where we want different expression to be used. To do a quick check that the formula worked, we can issue the following query:

```
SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
, Descendants([Ship Date].[Fiscal].[All Periods],[Ship Date].[Fiscal].[Month],SELF_AND_BEFORE) ON 1
FROM [Adventure Works]
```

Now we need to fix other attributes. Let's switch to the Calendar ones. First is seems to be straightforward - just do

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Quarter].MEMBERS)
  = ([Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Calendar].[Calendar Year]));
```

But there is a catch. ParallelPeriod won't work correctly in Calendar hierarchy ! Remember, that dates start from July 1, 2001 in the [Ship Date] dimension. ParallelPeriod really knows nothing about it, the way it works is exactly the way the Cousin function works, i.e. it finds the member of the hierarchy which is at the same relative position as the current one. Therefore, ParallelPeriod for January 2002 instead of going to January 2001 (which doesn't exist) goes to July 2001, February 2002 goes to August 2001 and so on ! Of course, in 2003 everything normalizes, since 2002 has all months, but the results for the first half of 2002 for ParallelPeriod are clearly wrong. This anomaly can be demonstrated by the following query

```
SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
, Descendants([Ship Date].[Calendar].[All Periods],[Ship Date].[Calendar].[Month],SELF_AND_BEFORE) ON 1
FROM [Adventure Works]
```

Therefore, we cannot use ParallelPeriod function, and instead will have to compute remaining attributes manually. It is actually pretty simple, since all we need to do is to go back fixed number of periods. For quarters we go back 4 quarters, for semesters - 2 semesters, for years - 1 year. This can be done with the Lag function and it leads us to the following statements to the MDX Script:

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Quarter].[Calendar Quarter].MEMBERS)
  = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Quarter].Lag(4));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Semester].[Calendar Semester].MEMBERS)
  = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Semester].Lag(2));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Year].[Calendar Year].MEMBERS)
  = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Year].PrevMember);
```

Note, that all of the scoping is done on the attribute members, excluding the All member. The All member is excluded in order to avoid mixed granularity, which will force expansion of the space above the attribute. We are OK with the space below, since we know that the granularities below will not be affected (because granularity below is removed by strong hierarchy rules). Now the query below will return correct results:

```
SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
, Descendants([Ship Date].[Calendar].[All Periods],[Ship Date].[Calendar].[Month],SELF_AND_BEFORE) ON 1
FROM [Adventure Works]
```

The only remaining uncovered attribute in the picture is [Calendar Week]. As before, we cannot use ParallelPeriod on it, because the first week happens to be Week 27, but we again can use Lag function to look 53 weeks back, i.e.

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Week].[Calendar Week].MEMBERS)
  = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar by Weeks].Lag(53));
```

We can verify correctness for the Weeks by using

```
SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
,[Ship Date].[Calendar By Weeks].MEMBERS ON 1
FROM [Adventure Works]
```

Finally, we can add proper formatting for the calculated measure -

```
FORMAT_STRING([Measures].[Prior Year Internet Sales Amount]) = 'Currency';
```

And the task is done ! (This is what Time Intelligence wizard should really generate).

[Image: image](http://www.mosha.com/msolap/images/DateLattice.gif) But now, when it appears that we are done, let's remember that the Date dimension has more attributes, although they don't participate in the user hierarchies. Indeed, we still have all those [Calendar Quarter of Year], [Week of Year], [Calendar Semester of Year], [Day of Month], [Day of Week], [Day of Year] etc. Actually AdventureWorks doesn't have all such possible attributes, and the relationships aren't defined strict, but if it had, then the lattice would've looked something like the picture on the right where the cardinalities of attributes are added for clarity (this diagram is courtesy of Marius Dumitru).

So far we've been focusing on the natural hierarchies, i.e. the hierarchies which lie on the path of attribute relationships. But let's also investigate what happen with the unnatural hierarchies, i.e. what about attributes which don't have any relationship to the [Calendar Year] attribute. To illustrate this, let's build several such unnatural hierarchies:

[Image: image](http://www.mosha.com/msolap/images/DateUnnaturalHierarchies.png)

Since we didn't do anything specific to those attributes, the initial reaction could be that our calculation won't work. But let's check it out using the following queries:

```
SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
,[Ship Date].[Calendar By Weeks].MEMBERS ON 1
FROM [Adventure Works]

SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
,[Ship Date].[Year By Weeks].MEMBERS ON 1
FROM [Adventure Works]

SELECT {[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} ON 0
,[Ship Date].[Year By Months].MEMBERS ON 1
FROM [Adventure Works]
```

Amazingly, all the queries work perfectly and return absolutely correct results. The key statement that made it happen is

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Year].[Calendar Year].MEMBERS)
  = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Year].PrevMember);
```

Here, we are moving the [Calendar Year] one attribute back using PrevMember function. Now remember what overwrite rules say about unrelated attributes - the unrelated attributes remain completely unchanged. Therefore, when we navigate to [2002].[August].[7] in the [Year By Months] hierarchy, the [Month of Year] remains August, and [Day of Month] remains 7 (this is my birthday, by the way). The only thing that changes is the [Calendar Year] - from [2002] to [2001]. As simple as that ! Now, I normally don't recommend to create unnatural hierarchies - there are some serious performance considerations, but I feel that in the case of Time dimension, where the cardinalities are very low, i.e. the dimension is pretty small - perhaps several thousand members, such unnatural hierarchies simplify the relative period calculations greatly. I.e. single line with straightforward PrevMember, as opposed to carefully crafted MDX Script in the first half of the article. For the reference, the entire MDX script is copied below:

```
CREATE [Prior Year Internet Sales Amount];

([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Date].MEMBERS) = ([Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year]));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Quarter].[Calendar Quarter].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Quarter].Lag(4));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Semester].[Calendar Semester].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Semester].Lag(2));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Year].[Calendar Year].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Year].PrevMember);
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Week].[Calendar Week].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar by Weeks].Lag(53));

FORMAT_STRING([Measures].[Prior Year Internet Sales Amount]) = 'Currency';
```

In summary, this article discussed the techniques for developing Time calculations in rich UDM multihierarchy dimensions. What's more important, I tried to show the importance of attribute relationships on the result of calculations, and the general principals used in this article should be applicable to other problem domains. Next time we will approach highly debatable subject of Running Sum calculations. While there is plenty of material published about this problem, from some of the respected OLAP experts, I feel that the last word wasn't yet spoken, and I will demonstrate my approach to this problem, which while will seem to be from the first view too simplistic compared to alternative proposals, in fact is the most correct and offers best performance.

---

## Slicer and axes interaction in MDX Part 1 - coordinate overwrites

_Published 2006-11-01 23:02_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/01/slicer-and-axes-interaction-in-mdx-part-1-coordinate-overwrites.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/01/slicer-and-axes-interaction-in-mdx-part-1-coordinate-overwrites.aspx))_

OLAP is often described as 'slice-and-dice', which reflects the fact that slicing is the most fundamental OLAP operation. Traditionally, in MDX, the slicing was done by using the WHERE clause. While Analysis Services 2005 introduced the notion of subselects, there are still very few client tools which take advantage of them (Excel 2007 and ReportBuilder are the only ones known to me.) The majority of client tools (and the list grows almost weekly at [http://www.mosha.com/msolap/util.htm](http://www.mosha.com/msolap/util.htm)) use the good ol' WHERE clause, and this will be the focus of this article. Prior to Analysis Services 2005, the behavior of WHERE clause was pretty straightforward - the tuple specified in it was set into the current coordinate, and then the query axes and cells were evaluated in that context. Analysis Services 2005 introduced two major changes: First, it became possible to use sets in the WHERE clause, i.e. what is commonly known as multiselect; Second, since AS2005 allows same attributes to be used across multiple hierarchies, it became possible to have same attribute both in the axis and in the WHERE clause. Multiselect deserves it own deep discussion, here we will focus on interaction of attributes between axis and WHERE clause.

Let's imagine, that we are using AdventureWorks cube, and we want to analyze Internet sales of Helmets. So we are moving [Product].[Subcategory].[Helmets] into the slicer (also known as Page Field in some tools), and we look at [Measures].[Internet Sales Amount] for measures. The typical query generated by normal tool would be something like (for clarity I will use fully qualified names as opposed to member unique names in all examples)

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

We get back single cell with value of $225,335.60 - and we know that this represents total of Internet Sales for Caps across all dimensions in the measure group. Now we want to get more insight into it, so we can analyze sales of caps against other dimensions, in a normal OLAP fashion. To see the distribution of sales by Ship Day of Week, we would use the following query

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,[Ship Date].[Day of Week].MEMBERS ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

We get a nice breakdown by day of week, notice that most sales happen on Sunday, and the total is of course the same - $225,335.60. Now, instead of day of week analysis, we want to see breakdown by color. The query to do that would be

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,[Product].[Color].MEMBERS ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

If we execute it, the results first seem to be OK - Red helmets account for $78,027.70, Blue helmets for $74,353.75 and Black helmets for $72,954.15. And the total is, of course, still the same - $225,335.60. But wait a second - Color attribute contains more then just 3 colors. There is also Grey and Silver and Yellow and so on. Where did all the other colors go ? We didn't use NON EMPTY clause in the query, so we cannot explain that the other colors were eliminated by it. What happens here, is that Analysis Services performs an implicit Exists operation between each of the query axes and the WHERE clause. We can easily confirm that by checking the result of this query

```
SELECT Exists([Product].[Color].MEMBERS,[Product].[Subcategory].[Helmets]) ON COLUMNS, {} ON ROWS
FROM [Adventure Works]
```

Indeed, only Red, Blue and Black show up. The reason why Analysis Services performs implicit Exists between axes and WHERE clause is one of the incarnations of autoexist behavior. The philosophy behind it is that only the tuple coordinate which show up in the dimension table exist in the multidimensional space, therefore there should be no way to get to the tuples (and therefore to cells) which have non-existing coordinates. The only place where Analysis Services doesn't perform autoexist is between different axes in the SELECT query, because it is impossible to do in general case. However, the cells at the intersection on non-existing tuple coordinates are always empty, it is not possible to assign any value to them.

OK, so far so good. Now let's try to see breakdown by product categories. We will put the [Product Model Categories] on the axis expanded up to the [Category] level, so the query will look like following:

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,Descendants([Product].[Product Model Categories].[All Products], [Product].[Product Model Categories].[Category], SELF_AND_BEFORE) ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

Let's run this query and... Wowowow - what did just happen ??? The results look absolutely unrelated to the question we were trying to ask. For the total we get $29,358,677.22 - that is 29 million dollars instead of 225 thousand that we were getting with all the queries above. And the only category showing up is Accessories (which makes sense because Helmet is in Accessory category), but the value for it is $700,759.96 - way below the total of 29 millions, but still more then three times above the expected $225,335.60 ! The first normal reaction to such results is to declare this a bug. Now, before I proceed, let me say upfront, that I absolutely agree that this behavior is broken and unusable. And at the end of this article you will find a solution how to get good and expected results without changing single thing about the query or the cube etc. The following paragraph is not an attempt to defend the clearly wrong results, it is an attempt to explain the logic behind the code that generated it.

To understand what happened in the last query, first thing we will notice that the hierarchy [Product Model Categories] used in the axis, and hierarchy [Subcategory] used in the WHERE clause share [Subcategory] attribute. The WHERE clause set this attribute to the [Helmets] coordinate, while both [All Products] and [Assessories] members of [Product Model Categories] hierarchy set it to the [All Subcategories] coordinate. So what should happen in case of such a conflict ? Normally, in calculations, if the current context has [Helmets] as current coordinate, and calculation specifies [All Subcategories], the calculation always overwrites the context. This is essential for MDX to work properly. I.e.

```
WITH MEMBER Measures.RatioToParent
  AS [Measures].[Internet Sales Amount] / ([Measures].[Internet Sales Amount],[Product].[Product Model Categories].Parent)
  , FORMAT_STRING = 'Percent'
SELECT Measures.RatioToParent ON COLUMNS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

The reason why this formula works and returns correct value of 32.16% is because after WHERE clause sets the current coordinate to (Category.Accessories, Subcategory.Helmets), the formula can overwrite it with [Product].[Product Model Categories].Parent, i.e. erasing the Helmets and leaving tuple to be just (Category.Accessories, Subcategory.[All Subcategories]).

Therefore, the thinking in design was that axes should behave similarly. I.e. MDX dictates the order in which parts of query are applied - WHERE clause is done first and set into current context. Then axes are executed in the context of WHERE clause. Therefore, if axes want to overwrite some attribute coordinates in the current context - they should be able to do so, just like calculations do ! This sounds like a logical thing to do, until we realize consequences. Basically, in our troubled query, the WHERE sets the context to (Category.Accessories, Subcategory.Helmets), but the ROWS axis overwrites it to coordinates (Category.Accessories, Subcategory.[All Subcategories]) and (Category.[All Categories], Subcategory.[All Subcategories]). Therefore the huge numbers that we saw - 29 million and 700 thousands are simply values for Internet Sales Amount for all sales and sales of Accessories respectively. And what makes the matters even worse is the fact, that even if there were no attribute overlap between axes and WHERE clause, like in the following query

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,[Product].[Category].MEMBERS ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

Here, there is no attribute overlap, since rows axis only contains Category attribute, and WHERE clause only contains Subcategories attribute. Yet the results are exactly the same (wrong) as in the previous query. The reason is because Subcategories and Category attributes are related, and Analysis Services makes sure that changing one affects the other. So now this seems like complete nightmare. If in the previous query example, perhaps client tools could do something and not allow queries with overlapping attributes (although this would be a serious limitation), for this query the client tool would need to analyze the attribute relationships, something that definitely should be transparent. So all this seems to be pretty broken, but the explanation above did sound reasonable - where is the hole in the logic ? There is a hole in the logic, and it stems from what we stated just a few paragraphs above. Remember that there is an implicit Exists between the axes and WHERE clause. This is different from how calculations apply to the current context. I.e. in the following query

```
WITH MEMBER Measures.CapsSales AS ([Measures].[Internet Sales Amount],[Product].[Product Categories].[Caps])
SELECT Measures.CapsSales ON COLUMNS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

Calculated member overwrites Helmets with Caps and it's fine, but in this query

```
SELECT ([Measures].[Internet Sales Amount],[Product].[Product Categories].[Caps]) ON COLUMNS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

We get empty set, because Caps don't exists together with Helmets. So it is clear that axes interact with current context differently from how calculations interact with it. Calculation overwrite current coordinates, and it is the desired behavior. But axes should not overwrite the current context !

So all this good and fine, but what are users to do ? Where is the solution ? Well, the solution here is simple. We realized that the way this shipped in AS2005 is clearly broken and inconsistent, and this is why this is fixed in SP2. SP2 should become available really soon now, and the change to the interaction between axes and WHERE is one of the most important changes there. Therefore, both of the queries below return the expected value of $225,335.60:

```
SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,Descendants([Product].[Product Model Categories].[All Products], [Product].[Product Model Categories].[Category], SELF_AND_BEFORE) ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]

SELECT
 {[Measures].[Internet Sales Amount]} ON COLUMNS
 ,[Product].[Category].MEMBERS ON ROWS
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Helmets]
```

Unfortunately, the fix only applies to the case of single member slicer, and doesn't quite work with multiselect, but as we noted at the beginning of the article, multiselect is a separate issue which should be discussed in a separate article.

---

## Budget Variance - A study of MDX optimizations: evaluation modes and NON_EMPTY_BEHAVIOR

_Published 2006-11-05 17:05_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/05/budget-variance-a-study-of-mdx-optimizations-evaluation-modes-and-non-empty-behavior.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/05/budget-variance-a-study-of-mdx-optimizations-evaluation-modes-and-non-empty-behavior.aspx))_

According to OLAP Survey, the number one objective in building OLAP systems is performance. Certainly postings in newsgroups and forums confirm that finding. It is safe to say, that the most frequent question people are asking is "How do I optimize the following MDX...". Optimizing MDX is both science and art. It requires a mix of knowledge of MDX constructs, familiarity with UDM concepts and some basic understanding of how query optimizer works. But what I find the most difficult, is to understand the real problem behind the question. Most of those require deep insight into the concrete model and intimate knowledge of the business logic driving the requirements. Often these details obscure the technical question enough that either nobody is brave enough to take a shot at it (certainly, myself, if I didn't understand the issue after reading it - I am unlikely to engage) or a long thread starts which sinks in additional details and clarifications, and at the end even if the answer is both correct and improves performance, it is not easy to extract the core of the idea behind the optimization and generalize it enough to apply to other scenarios.

This is why, I decided to demonstrate some of the MDX optimization techniques using the simplest example possible. We will be talking about Budget Variance today. Budget Variance is simply difference between the Actual and, well, the Budget. The MDX expression for it is nothing more sophisticated then Actual - Budget. Yet, after we will consider all the related things, we will see how to achieve several thousand fold performance improvements. The techniques used below are fairly simple, and hopefully are applicable to the wide range of scenarios. I will also try to explain what is happening "behind the scenes" as we progress.

**Budget Variance problem setting**

Now, it turns out that in Accounting, Budget Variance is not always computed as Actual-Budget. For the Expense accounts it actually should be computed as Budget-Actual. This rule is so common, that in Essbase, there is a special built-in function - @VAR - which does exactly that, i.e. @VAR(Actual, Budget) will return Actual-Budget for "No Expense" accounts, and Budget-Actual for "Expense" accounts. More information about @VAR can be found [here](http://www-306.ibm.com/software/data/db2/db2olap/v81docs/techref/trcmds/funclist.htm#@var). So we would want to do the same in MDX. Additional requirement for computing Budget Variance is to take into account the fact that Budget is not entered at every cell in the cube. There are areas where Budget is not defined, even thought that Actuals do exist everywhere. At these cells we need to leave Budget Variance empty as well. If we look inside Adventure Works cube, for example, we will see that the Budget is entered only for the first day of each month. This is actually an unusual approach (although a valid one). Usually, Bugdets are defined in separate measure group, which have different granularity from the Actuals measure group, i.e. for Date dimension Budget would have granularity on Months rather then on Dates. Anyway, even with such designs missing Budgets are normal.

Now, if we open Adventure Works cube, we will discover that it already have a calculation for Budget Variance, which satisfy all of our requirements. Below is the relevant fragment of MDX Script:

```
Create Member CurrentCube.[Scenario].[Scenario].[Budget Variance]
 As Case
        When IsEmpty
             (
                (
                  [Measures].[Amount],
                  [Scenario].[Scenario].[Budget]
                )
             )

        Then "Not Budgeted"

        When [Account].[Account Type].CurrentMember Is
             [Account].[Account Type].[Expenditures]
             Or
             [Account].[Account Type].CurrentMember Is
             [Account].[Account Type].[Liabilities]

        Then ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )

        Else ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
    End,

Format_String = "Currency",
Non_Empty_Behavior = { [Measures].[Amount] }
```

Before we can proceed, we will have to fix few minor things about this expression

1\. We will replace "Not Budgeted" with NULL. Assigning strings to the values is usually not a good idea, both from performance and correctness point of view. The correctness piece is basically because if we will ever build calculation which relies explicitly or implicitly on [Budget Variance] - the chances are it won't work well when it will get fed strings. If it is desired to show string "Not Budgeted" to users, it can be relegated to FORMAT_STRING property instead.

2\. The checks on [Account Type] attribute rely on the attribute overwrite rules to decode Account Type when current coordinate is set to Account. Unfortunately, this decoding doesn't happen in parent-child dimensions between the key or parent and other attributes. Therefore the check for Account Type will not work correctly. We will have to replace it to the explicit checks on .Properties("Account Type"). This is not an ideal scenario (just think what would happen if Accounts didn't have grain, but Account Type did), but unfortunately this is the only way to overcome the above mentioned limitation of parent-child

3\. Finally, Non_Empty_Behavior is defined completely wrong, since, obviously, [Budget Variance] does not behave equivalent to Measures.Amount with respect to NULLs. Luckily, since it was enclosed in { }'s, AS will ignore it (at least until SP2 is out) on everything but calculated measures - and this is not a calculated measure. So no harm is done, but since it is defined incorrectly, we will remove it.

After these changes, the modified version will look like following:

```
Create Member CurrentCube.[Scenario].[Scenario].[Budget Variance]
AS Case
        When IsEmpty
             (
                (
                  [Measures].[Amount],
                  [Scenario].[Scenario].[Budget]
                )
             )

        Then NULL

        When [Account].[Accounts].CurrentMember.Properties("Account Type") = "Expenditures"
             Or
             [Account].[Accounts].CurrentMember.Properties("Account Type") = "Liabilities"

        Then ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )

        Else ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
    End
,Format_String = "Currency";
```

The rule here is that Expenditures and Liabilities account types are considered expenses. The expression here uses Case operator instead of more traditional two nested IIFs, which probably makes it look a little nicer. Case operator has always been part of OLEDB for OLAP specification since the very first version, but it was first implemented only in Analysis Services 2005 version.

Now, let's measure the performance of this expression. Since it will be working very fast on a single cell, we will force computation of it on a lot of cells. But we also don't want to make the resultset huge, because then there will be a lot of time spent serializing it, sending back to the client and receiving on the client. So we will make query to return a single cell, but this cell will add up lots of others. The query to do this is following:

```
WITH MEMBER Measures.PerfTest AS
  SUM(
      [Date].[Date].[Date]
    * [Department].[Department].[Department]
    * [Organization].[Organization].[Organization]
    * [Destination Currency].[Destination Currency].[Destination Currency]
    , Measures.Amount)
SELECT
  [Scenario].[Scenario].[Budget Variance] ON 0
 ,[Account].[Accounts].[Conferences] ON 1
FROM [Adventure Works]
WHERE Measures.PerfTest
```

There are 1158 dates, 14 organizations and destination currencies and 7 departments - so in the crossjoin we are summing up 1,588,776 cells. On my laptop, Profiler reveals that this query takes 27.172 seconds, which corresponds to the rate of about 58471 cells per second. I think everybody would agree that for such a simple calculation this is somewhat slow. Now, just for the interest, let's rewrite the calculation to use IIF function:

```
Create Member CurrentCube.[Scenario].[Scenario].[Budget Variance Iif] AS
 IIF(IsEmpty(
               (
                  [Measures].[Amount],
                  [Scenario].[Scenario].[Budget]
                )
               )
     , NULL
     , IIF([Account].[Accounts].CurrentMember.Properties("Account Type") = "Expenditures"
           Or
           [Account].[Accounts].CurrentMember.Properties("Account Type") = "Liabilities"
         ,( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
           -
          ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )

         ,( [Measures].[Amount],[Scenario].[Scenario].[Actual] )
           -
          ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
        )
      )
, FORMAT_STRING = "Currency";
```

Executing the same query, we observe the running time of 1.484 seconds. This is about 20 times faster then with Case operator, so obviously query optimizer uses very different execution plan. In order to understand what's going on we need to talk a little about how calculation engine works and about different evaluation modes that it can use to build execution plans.

**Evaluation Modes**

After FE analyzes the query and the calculations in the cube which can apply to it, it ends up with data structure which can be described as list of cube subspaces and MDX expressions trees which should be computed for each subspace. These subspaces are simply subcubes with single granularity - i.e. exactly same subcubes which SE uses to read data from partitions - i.e. the same ones reported in the "Query Subcube" event in Profiler (see more details about it [here](http://sqlblog.com/WebLog/mosha/archive/2006/01/05/cache_prefetching.aspx)). Now, FE needs to apply the expression to the entire subcube. There are different algorithms used for that - and they are called **evaluation modes**. While there are several evaluation modes inside AS, the most important taxonomy divides them into two groups:

- Cell by cell evaluation mode (aka naive mode)
- Bulk evaluation mode

The cell by cell evaluation mode is straightforward one - the code iterates over all the cells in the subcube, updates current coordinate in the context and applies MDX expression to the current cell from scratch, i.e. as if the expression never saw all the preceding cells. This means, that the expression needs to prepare its data structures needed for computations etc for every single cell in the subcube. Obviously, this is the least efficient calculation mode, but it is also the simplest one from the code point of view, and it serves as a fallback when no other evaluation mode can be applied.

Bulk evaluation modes are trying to be smarter. They are carefully inspecting both the subcube and the expression tree and try to exploit the fact that the same expression must be evaluated over all cells in the subcube. For example, it can detect that the expression really depends only on some attributes, and these attributes change slowly, or even remain constant over the given subcube. One such example could be member functions such as PrevMember or semiadditive aggregation LastChild. Both of them only depend on attributes in the Time dimension, and if query had Time attributes only in slicer and not in the axes, then PrevMember and/or LastChild can be executed only once for the entire subcube ! There are many other examples, but it is clear that different MDX functions can optimize differently, therefore choice of evaluation mode depends heavily on the MDX functions inside the execution tree.

So, obviously, we will prefer the execution plans which use bulk evaluation modes over cell-by-cell evaluation modes. The best way to detect which one was used is to watch the PerfMon counter MSAS 2005:MDX\\Total cells calculated. It pretty much shows number of cells which were computed using cell-by-cell evaluation mode. So if we run query using [Budget Variance] calculated member, we will see that the value of this counter is incremented by 1,589,209. On the other hand if we run query using [Budget Variance Iif], the counter is incremented by 1. Let's explain also where this 1 is coming from. Basically, this is for the single cell defined by the query before SUM unrolls the crossjoin set. Query optimizer uses cost vs. benefit argument which say that if we compute small amount of cells (like single cell), it shouldn't bother going with bulk evaluation mode, because there are some upfront costs for building bulk evaluator, and it isn't worth doing - computing this cell in cell-by-cell mode will be faster.

So now we can explain why IIF was so much faster then CASE. Simply because IIF has code written for it which supports bulk evaluation mode, and CASE doesn't. That was simply a matter of priorities. Writing good bulk evaluators is not simple, so we had to prioritize which ones to work on first. IIF is a hugely popular MDX function (in this [study](http://www.mosha.com/msolap/articles/mdxpopularfunctions.htm), that I've done, it came as the second most popular MDX function, behind only CurrentMember). Also, IIF is simpler then CASE, because it only deals with two branches, while CASE can have arbitrary number of branches. So hopefully, as CASE gains more popularity, it will get its own bulk evaluator implemented in the next version of AS. (Don't black-cross CASE completely, because while currently it is less efficient then IIF, it doesn't matter much if query is touching only a small number of cells, and CASE has a benefit of MDX code looking more readable).

Well, we are still not done by any means. 1.5 seconds sounds OK for 1.5 million of cells, but we still can do much better then that - let's see how !

**Avoid run-time checks**

Readers of my blog know that I always try to write my calculations to avoid IIF and try to use SCOPE instead (for example see discussions [here](http://www.mosha.com/msolap/articles/mdxcomparinglevels.htm) and [here](http://www.mosha.com/msolap/articles/mdxmultiselectcalcs.htm)). There is a very good reason for it - IIF implies doing condition checks done during run-time, i.e. dynamic checks, as opposed to SCOPE, which is resolved only once, when MDX script is evaluated, i.e. static checks. And there is also another, even more important reason for that, we will discuss it later in this article. So let's try to rewrite our expression without IIFs. The part about checking the Account Type for Expenses vs. Non Expenses is fairly straightforward:

```
Create [Scenario].[Scenario].[Budget Variance Ex];
SCOPE ([Measures].[Amount], [Scenario].[Scenario].[Budget Variance Ex]);
  this = [Scenario].[Scenario].[Actual] - [Scenario].[Scenario].[Budget];
  {[Account].[Account Type].[Expenditures], [Account].[Account Type].[Liabilities]} = [Scenario].[Scenario].[Budget] - [Scenario].[Scenario].[Actual];
  Format_String(this) = "Currency";
END SCOPE;
```

Let's note couple of things here. First we create the calculated member [Budget Variance Ex] without expression, which means it is going to evaluate to NULL everywhere. Then we SCOPE on it, and on Amount measure. Scoping on Amount allows us to drop it from the tuples in the Actual-Budget expressions, which simplifies the formula. It also enhances the meaning. The original [Budget Variance] redirected to hardcoded Measures.Amount everywhere, independent of the current measure. This means that if the current measure was [Internet Sales Amount], [Budget Variance] would work with Amount. The script above, on the other hand, makes [Budget Variance Ex] to return NULL if the current measure is not Amount - which makes it more clear to the user (although since this calculated member is only included in Finance perspective, it makes the point above a little moot). Anyway, the logic first set the value to always be Actual-Budget, and on the next line overwrites this to be Budget-Actual.

Unfortunately, we need to be reminded again, that attribute overwrite rules do not work in parent-child dimensions for decoding regular attributes from key or parent attributes. Had Account not been parent-child, then the solution above would've worked fine, but since it is parent-child, it won't work correctly. Any attempt to fix it by trying to do something like

```
Filter(Account.Account.Account.MEMBERS, Account.Account.CurrentMember.Properties("Account Type") = "Expenditures") =
  [Scenario].[Scenario].[Budget] - [Scenario].[Scenario].[Actual];
```

Won't work either - because the filter set on key or parent attribute of parent-child cannot be used in the SCOPE (it causes "arbitrary shape" error). So we are left out of options, and we have to use IIF to check for the Account Type. But there is another IIF - the one which checks whether or not Budget is empty. First it seems that it will be impossible to get rid of that IIF either - after all it is data dependent check - how can it be replaced by SCOPE ? It's true that it cannot be replaced by SCOPE, but there is a little trick that can be played here. We notice that the IIF is in the following form: IIF(IsEmpty(Budget), NULL, expr) - i.e. when Budget is NULL, we want the expression to evaluate to NULL. This can be achieved by multiplying the Budget with expression, i.e. to write instead the above IIF simply Budget\*expr. Well, this has a little problem, of course, that our result is now incorrect, because it is multiplied by Budget. So to make it correct, we will divide back by Budget, i.e. Budget\*expr/Budget. And since in MDX NULL/NULL is still NULL, this should work correctly.

So the final script will look the following

```
Create [Scenario].[Scenario].[Budget Variance Trick];
SCOPE ([Measures].[Amount], [Scenario].[Scenario].[Budget Variance Trick]);
  this = [Scenario].[Scenario].[Budget]*
     IIF(
             [Account].[Account].CurrentMember.Properties("Account Type") = "Expenditures"
               Or
             [Account].[Account].CurrentMember.Properties("Account Type") = "Liabilities"
         ,[Scenario].[Scenario].[Budget] - [Scenario].[Scenario].[Actual]
         ,[Scenario].[Scenario].[Actual] - [Scenario].[Scenario].[Budget])/[Scenario].[Scenario].[Budget];
  Format_String(this) = "Currency";
END SCOPE;
```

It sounds like we are doing more work then before - after all we have this extra floating point multiplication and division operations, which are somewhat expensive. So let's execute our query using [Budget Variance Trick] calculated member and measure the performance. Checking the profiler, it finishes in... WOW !!! It finishes in whooping 31 milliseconds. That is 0.031 seconds !!! In fact, I suspect that it actually takes even less then that, but we are now running on the edge of Profiler Trace sensitivity - it cannot accurately detect duration down to milliseconds. But even if it is exactly 31 milliseconds - it is a great result. It is so great, that it raises the question - how was it possible to compute 1.5 million cells so fast ? The explanation is in the next chapter.

**Bulk evaluation mode and NON_EMPTY_BEHAVIOR**

So, how was it possible to compute 1.5 million cells under 31 milliseconds ? The answer is - the engine didn't actually compute 1.5 million cells - it computed much less then that ! I have written in the past about execution plans built for multiplication operator in [this article](http://www.mosha.com/msolap/articles/multiplication_perf.htm). Basically, the bulk evaluator of multiplication operator realizes, that if the first operand of the multiplication operator is NULL, then the result of multiplication is going to be NULL as well. Therefore it only asks for the cells where first operand is going to be non-NULL. First operand is Budget, and we already mentioned before, that Budgets are only entered for the first day of month, therefore we know that at least 97% of the data we are iterating over is going to be empty, and in the worst case we will iterate only 1/30 of the data, but probably even less then that. 1.5 seconds/30 gives us 50 milliseconds right there - that's the trick.

Now, after we recovered from all the joy, let's look again at the solution. It works fast, but there is something inelegant about it. We had to do this redundant multiplication and division just to trick the query optimizer. Not cool. And what about cases when Budget happens to be not NULL, but 0 ? Well, then we are going to get division by zero which will result in these ugly #1.INF values. Of course, it is possible to protect against this as well - but this is going too far. There must be a better way to handle this. And, indeed, there is a better way. It is possible to give query optimizer a hint, to describe exactly which cells aren't worth to even look at, because the result of expression is going to be NULL anyway. This hint is called NON_EMPTY_BEHAVIOR calculation property. Now, people who worked enough with Analysis Services 2000 heard about NON_EMPTY_BEHAVIOR. It was a property of calculated measures only, and it could be only a single physical measure, and it was used only as optimization hint for NON EMPTY clause. Looks like we have nothing of that here - no calculated measure, no real measure to point to, and, above all, there is no NON EMPTY anywhere in our example. Welcome to Analysis Services 2005, which completely redefines and extends to great lengths what NON_EMPTY_BEHAVIOR is. It is a calculation property, (much like FORMAT_STRING or BACK_COLOR) which can be set on any subset of cells in the cube, and the value is another MDX expression. I.e. the most generic syntax for it is:

```
NON_EMPTY_BEHAVIOR(<subcube>) = <expression>;
```

The meaning is, that for all cells covered by the given \<subcube>, the values at these cells are guaranteed to be empty if \<expression> evaluates to NULL. Note that there is no "if and only if" requirement - the cells are allowed to be NULLs even if the \<expression> is not NULL, but if the \<expression> is NULL, then the cell will have to be NULL as well. This is very powerful hint, and it is very important to use it correctly. Because query optimizer trusts the author of MDX script, that expressions for NON_EMPTY_BEHAVIOR are defined correctly - if they are not correct, then the cell values could get unpredictable results, depending on the execution plan chosen by the query optimizer.

Now, let's see how can we apply this to our case. We can prove mathematically, that the following is true. If we have MDX expression of the form

```
<subcube> = IIF( IsEmpty(<empty-expression>), NULL, <else-expression> );
```

then it is always correct to define

```
NON_EMPTY_BEHAVOIR(<subcube>) = <empty-expression>;
```

And in order to guarantee that FE will pick it, it's better write it this way:

```
SCOPE (<subcube>);
 this = IIF( IsEmpty(<empty-expression>), NULL, <else-expression> );
 NON_EMPTY_BEHAVOIR(this) = <empty-expression>;
END SCOPE;
```

Definitely, the pattern of IIF(IsEmpty(...), NULL, ...) is very common. And, of course, what is true for IIF function is also true for similar CASE operator. So, let's go back to our original [Budget Variance] formula, and add the appropriate NON_EMPTY_BEHAVIOR to it. The original one will become

```
Create Member CurrentCube.[Scenario].[Scenario].[Budget Variance]
AS Case
        When IsEmpty
             (
                (
                  [Measures].[Amount],
                  [Scenario].[Scenario].[Budget]
                )
             )

        Then NULL

        When [Account].[Accounts].CurrentMember.Properties("Account Type") = "Expenditures"
             Or
             [Account].[Accounts].CurrentMember.Properties("Account Type") = "Liabilities"

        Then ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )

        Else ( [Measures].[Amount],[Scenario].[Scenario].[Actual] )
             -
             ( [Measures].[Amount],[Scenario].[Scenario].[Budget] )
    End
,Format_String = "Currency"
,Non_Empty_Behavior = ([Measures].[Amount],[Scenario].[Scenario].[Budget]);
```

Or the way I actually prefer to write it

```
Create [Scenario].[Scenario].[Budget Variance];
SCOPE ([Measures].[Amount], [Scenario].[Scenario].[Budget Variance]);
  this =
    Case
        When IsEmpty([Scenario].[Scenario].[Budget])
        Then NULL

        When [Account].[Accounts].CurrentMember.Properties("Account Type") = "Expenditures"
             Or
             [Account].[Accounts].CurrentMember.Properties("Account Type") = "Liabilities"

        Then [Scenario].[Scenario].[Budget] - [Scenario].[Scenario].[Actual]
        Else [Scenario].[Scenario].[Actual] - [Scenario].[Scenario].[Budget]
    End;
  Format_String(this) = "Currency";
  Non_Empty_Behavior(this) = [Scenario].[Scenario].[Budget];
END SCOPE;
```

Now, if we will execute our test query using either one of these definitions, the Profiler shows running time of 47 milliseconds (0.047 second). We will consider this a good result and won't optimize further.

In conclusion, in this article we used as example a simple problem of computing Budget Variance, but on the way we discussed different evaluation modes that query optimizer can choose from, and importance of directing it to the best one. The most important tuning feature is NON_EMPTY_BEHAVIOR hint, but it should be used very carefully in order to preserve correctness of results.

---

## Visual Totals and Distinct Count

_Published 2006-11-07 21:36 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/07/visual-totals-and-distinct-count.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/07/visual-totals-and-distinct-count.aspx))_

One of the most talked about improvements in Analysis Services 2005 was support for Distinct Count measure over arbitrary set of members. I.e. the user can select subset of members over which he wants to get the value of Distinct Count measure, and it gives correct results, whereas in Analysis Services 2000 it would return an error. The support extends on all possible ways to do it - through MDX function Aggregate (the most common and therefore the most discussed approach), sets in the WHERE clause, subselects, CREATE SUBCUBE statement, dimension security Visual Totals, grouping cubes - and lastly through MDX function VisualTotals and through "Default MDX Visual Mode" command and connection string property. The last two are the subject of this article. It is well known, that both Excel and OWC by default show the visual totals in the Pivot Table, i.e. if some of the hierarchy members are hidden, then the totals reflect only the selected members. Excel before 2007 version achieved that by setting "Default MDX Visual Mode=1" on the connection string, and then let Analysis Services to automatically determine when visual totals are needed. OWC took more explicit approach by creating session sets using VisualTotals function to affect the way totals were calculated. Excel 2007 also uses VisualTotals function, but with the query sets. In either case, the internal implementation for both "Default Visual Totals Mode" and for VisualTotals function is exactly the same, so the results are the same as well and performance is the same as well.

Let's check how Distinct Count measures work with VisualTotals. We will use Adventure Works cube, which has [Internet Order Count] measure with DistinctCount aggregation set on it. We will emulate the queries generated by Excel 2007 or OWC. Let's first look at breakdown of Internet Order Count by Product Categories:

```
select [Measures].[Internet Order Count] on 0
,Descendants([Product].[Product Categories].[All Products],[Product].[Product Categories].[Category],SELF_AND_BEFORE) on 1
from [Adventure Works]
```

We get a total of 27,659 orders. Now, let's hide Components and Clothing categories, and leave only Accessories and Bikes:

```
select [Measures].[Internet Order Count] on 0
,visualtotals({[Product].[Product Categories].[All Products]
,[Product].[Product Categories].[Category].&[4]
,[Product].[Product Categories].[Subcategory].&[26]
,[Product].[Product Categories].[Subcategory].&[27]
,[Product].[Product Categories].[Category].&[1]})
on 1
from [Adventure Works]
```

The total is still 27,659 0 which is still correct, since we didn't turn Visual Totals yet. By applying VisualTotals function we will get

```
select [Measures].[Internet Order Count] on 0
,VisualTotals({[Product].[Product Categories].[All Products]
,[Product].[Product Categories].[Category].[Accessories]
,[Product].[Product Categories].[Category].[Bikes]}) on 1
from [Adventure Works]
```

Now, as expected, the total drops to 26,166 - since we excluded some categories. Of course, since the measure is DistinctCount, the total is always less (or equal) then the sum of the components. So far - so good. Let's now do one more step, and drill down into Accessories:

```
select [Measures].[Internet Order Count] on 0
,VisualTotals({[Product].[Product Categories].[All Products]
,[Product].[Product Categories].[Category].[Accessories]
,[Product].[Product Categories].[Category].[Accessories].Children
,[Product].[Product Categories].[Category].[Bikes]}) on 1
from [Adventure Works]
```

Since we included all the children of Accessories - the total didn't change - it is still 26,166 as expected. Now we will hide everything but Bike Racks and Bike Stands.

```
select [Measures].[Internet Order Count] on 0
,VisualTotals({[Product].[Product Categories].[All Products]
,[Product].[Product Categories].[Category].[Accessories]
,[Product].[Product Categories].[Subcategory].[Bike Racks]
,[Product].[Product Categories].[Subcategory].[Bike Stands]
,[Product].[Product Categories].[Category].[Bikes]}) on 1
from [Adventure Works]
```

Now we expect the total count to decrease, as well as count for Accessories, since we only have two subcategories underneath it. And indeed, the value of Accessories drops from 18,208 to 577. However, we notice that value for All Products stays the same as before - 26,166. This is clearly wrong ! We want count in grand total to be visual total of Accessories and Bikes, and Accessories is a visual total of its subcategories - this is the way it works with all other measure aggregation functions. However it turns out, that Analysis Services 2005 shipped with a limitation, that for DistinctCount measures, nested Visual Totals don't work - they go only one level down.

While it could've been documented and positioned as a limitation - in user's eyes this is really a bug - they get wrong results. Perhaps Analysis Services 2000 behaved better - because while it didn't produce the correct answer, it also didn't produce incorrect answer - it simply gave up and produced an error. Another scenario where nested visual totals would produce wrong results is with many-to-many dimensions, which are really similar to Distinct Count - but instead of counts they compute Distinct Sum. Wrong results are always a bad thing, therefore in SP2 the implementation of Visual Totals (both function and the mode) underwent serious change. Internally, this implementation got unified with implementation of visual totals for subselects - so now they all behave similarly. Running the last query with SP2 produces correct answer for [All Products] - 15,599. Additional bonus of changed implementation is that not only it is now always correct for nested visual totals of Distinct Count and many-to-many dimensions, but also the fact that this implementation usually delivers much better performance, since the layer at which visual totals are computed pushed from the calculations of FE deeper into SE layers.

---

## What are the natural hierarchies and why they are a good thing

_Published 2006-11-09 21:12 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/09/what-are-the-natural-hierarchies-and-why-they-are-a-good-thing.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/09/what-are-the-natural-hierarchies-and-why-they-are-a-good-thing.aspx))_

Analysis Services 2005 Service Pack 2 is just around the corner. Microsoft released the [list of improvements made in SP2](http://download.microsoft.com/download/2/B/5/2B5E5D37-9B17-423D-BC8F-B11ECD4195B4/WhatsNewSQL2005SP2.htm). While many of them are self-explanatory, others could benefit from more explanations. I already wrote about two very important improvements - [interaction between WHERE and axes](http://sqlblog.com/WebLog/mosha/archive/2006/11/01/slicer_axis_interaction.aspx), and [Visual Totals changes](http://sqlblog.com/WebLog/mosha/archive/2006/11/07/visual_totals_dc.aspx). Today, [this thread](http://www.sql.ru/forum/actualthread.aspx?tid=360352) raised a question about the following improvement:

- _A warning message now appears when a user-defined hierarchy is not defined as a natural hierarchy._

The user was wondering, what are the _natural hierarchies_, how can user-defined hierarchy be defined as natural or unnatural, and why is it so bad to have user-defined hierarchy unnatural that the warning message has to appear. So, I realized, that this probably was one of the vaguer items on the list and offered my explanation. This post is a short translation of the forum thread to English.

First, let's find out what natural hierarchies are. While there were many (justified!) complains about product documentation, the concept of natural hierarchies is in fact documented on MSDN. To find this information on MSDN, we can use [Live Search](http://search.live.com/results.aspx?FORM=IE7&q=natural+hierarchy+site%3Amsdn.microsoft.com) from Microsoft restricting on msdn.microsoft.com domain (until recently, Live Search didn't index MSDN well, so use of another search engine worked better. But this issue is now resolved, and in my experience, Live Search now returns more, better and more relevant results while searching MSDN then any other search engine). The very first link is an [Introduction to MDX Scripting whitepaper](http://msdn.microsoft.com/library/default.asp?url=/library/en-us/dnsql90/html/IMDXSMSS05.asp), which contains the following definition:

> _A natural hierarchy is composed of attributes where each attribute is a member property of the attribute below. For example, the **Geography** hierarchy **Country**, **State**, **City** and **Name** is a natural hierarchy if **City** is a member property of **Name**; **State** is for **City**; and **Country** is for **State**. The hierarchy **Gender-Age** is not a natural hierarchy because **Gender** is not a member property of **Age**._

So the concept of natural hierarchies is tightly related to the concept of related attributes. Obviously, all the attribute hierarchies are already natural. With respect to number of levels, attribute hierarchy can have

- Single level - when attribute is marked as non-aggregatable. One level hierarchies are always natural, because there is nothing to relate to !
- Two levels - when attribute is marked as aggregatable. But the first level is 'All' level, and it is related to any attribute
- Variable number of levels for Parent attribute hierarchy in Parent-Child. This is an unusual case, when single attribute unfolds into multiple levels, but the way Parent-Child hierarchy is build, is by respecting relationships between members, therefore this hierarchy is natural as well

Now that we know what natural hierarchies are, how can we make user-defined hierarchy natural or not. Again, Live Search is our friend, and we get the following BOL article: "[Specifying Attribute Relationships Between Attributes in a User-Defined Hierarchy](http://msdn2.microsoft.com/en-us/library/ms166553.aspx)", which walks step by step through the process in UI.

Now, to the most important question of all - why natural hierarchies are so important. Why SP2 bothered to introduce a special warning if user-defined hierarchy turned out unnatural. Well, there is plenty of materials published on importance of attribute relationships. It simply cannot be underestimated both from the performance point of view and , in the presence of calculations, from correctness point of view. I will add two more reasons which are often missed, but which are more closely related specifically to natural hierarchies and less to the general subject of attribute relationships:

1\. Due to the fact that natural hierarchies always maintain one-to-many relationship between levels, they can be used internally for decoding of attribute values. Therefore, natural hierarchies are always processed into _materialized hierarchies_ in AS2005. I.e. the entire hierarchy is computed and optimized for querying. On the other hand, unnatural hierarchies are kept as _non-materialized_, which means that any query to unnatural hierarchy will involve SE query (it can be spotted in Profiler as Dimension Query Subcube event) which is much more costly then going to the prebuilt data structures of materialized natural hierarchies.

2\. Unnatural hierarchies tend to produce infamous _arbitrary shape subcubes._ The problem with arbitrary shapes is that they cannot be used in all contexts (for example SCOPE's cannot deal with them and raise an error), and in the contexts where they are accepted, there is a huge performance penalty associated with dealing with arbitrary shapes. Other then the fact that the code which deals with arbitrary shape subcubes is much more complex (and therefore slower), there are more significant ramifications of them:

- Bitmap indexes cannot be utilized as efficiently as with normally shaped subcubes
- Most of the caching subsystem have difficulties finding arbitrary shaped subcubes in the cache. This point actually leads us to another improvement in SP2 which probably needs a little bit more explanation. The document says "_MDX query performance has been improved with respect to ..., arbitrary shapes, ..._". This refers to the fact, that the caching subsystem has been improved to detect the arbitrary shaped caches within the execution context of single MDX query - something that wasn't possible before SP2. However, such arbitrary shaped caches still cannot be easily detected and therefore reused between the queries.

It should be clear by now, that whenever possible, unnatural hierarchies should be avoided. But this doesn't mean that unnatural hierarchies are always bad ! Any guidance should be considered within its reasoning. For example, in my article about [Time Calculations in UDM](http://sqlblog.com/WebLog/mosha/archive/2006/10/25/time_calculations_parallelperiod.aspx), I showed how using unnatural hierarchies in the form Year -> QuarterOfYear -> MonthOfQuarter -> DayOfMonth, actually simplifies a lot writing time relation calculations. I guess my rule of thumb is following:

If there are two attributes in the dimension, attribute A with cardinality N and attribute B with cardinality M, then

- If cardinality of CrossJoin(A,B) is equal to M, then A is related to B, the relationship should be defined, and A -> B hierarchy is natural
- If cardinality of CrossJoin(A,B) is equal to (or very close to) N\*M, then A and B are fully (or very close to fully) independent, and A -> B hierarchy is a "good" unnatural hierarchy
- If cardinality of CrossJoin(A,B) is only a little bit greater then M, then A is almost related to B, and perhaps the key of B can be modified (for example by making it composite key to include key of A as well) to make them really related. If this is not possible, then A -> B hierarchy is unnatural, and it is "bad" unnatural hierarchy

Again, this rule of thumb should not be taken literally, but always applied in the context of the actual scenario.

---

## Slicer and axis interaction in MDX Part 2 - Implicit Exists

_Published 2006-11-12 14:49_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/12/slicer-and-axis-interaction-in-mdx-part-2-implicit-exists.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/12/slicer-and-axis-interaction-in-mdx-part-2-implicit-exists.aspx))_

Last time we talked about interaction [between slicer and axes](#slicer-and-axes-interaction-in-mdx-part-1---coordinate-overwrites) in MDX SELECT query, we focused on how coordinate overwrite rules changed in SP2 to make actual results the same as expected results. This time we will discuss the implicit Exists between slicer and axes. We touched briefly on this subject, but it actually deserves more discussion. Let's start with basic example:

```
SELECT {} ON 0
, [Product].[Product].[Product] ON 1
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Pedals]
```

Even though we asked for all products on rows, we are only getting 7 products in the resulset - all products from the Pedals subcategory. The reason is an implicit Exists between rows axis and slicer axis - i.e. rows actually returned

```
Exists([Product].[Product].[Product], [Product].[Subcategory].[Pedals])
```

This seems to be logical and good, but let's try now something a little bit more complex. Let's suppose that we are analyzing our heaviest products (perhaps because they cost us extra shipping fees). The query to look at 5 heaviest products would be

```
WITH MEMBER Measures.ProductWeight AS Product.Weight.CurrentMember.MemberValue
SELECT
Measures.ProductWeight on 0
,TopCount([Product].[Product].[Product],5,Measures.ProductWeight) on 1
FROM [Adventure Works]
```

We got the top 5 products by weight - turns out that Rear and Front Wheels can be really heavy (In fact they are much heavier then the whole bike for some reason! Perhaps there are data quality problems in Adventure Works ?). Now we want to focus more on the Pedals subcategory, so we naturally change the query to

```
WITH MEMBER Measures.ProductWeight AS Product.Weight.CurrentMember.MemberValue
SELECT
Measures.ProductWeight on 0
,TopCount([Product].[Product].[Product],5,Measures.ProductWeight) on 1
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Pedals]
```

But this time, the result comes empty ! This looks really wrong. Well, the result can be explained - if we do implicit Exists between top level axis set and slicer axis, then we would get

```
Exists(TopCount([Product].[Product].[Product],5,Measures.ProductWeight), [Product].[Subcategory].[Pedals] )
```

And since we already saw that top 5 heaviest products are all wheels - none of them exists with Pedals subcategory - so the result is empty. This explanation might sound reasonable, but it doesn't help users - whatever the technical details of the design is - the result is counterintuitive, and the users will consider it as a bug. Especially, after we notice, that subselects behave really good in the very same scenario:

```
WITH MEMBER Measures.ProductWeight AS Product.Weight.CurrentMember.MemberValue
SELECT
Measures.ProductWeight on 0
,TopCount([Product].[Product].[Product],5,Measures.ProductWeight) on 1
FROM
(SELECT [Product].[Subcategory].[Pedals] ON 0
 FROM [Adventure Works])
```

We get, as expected, top 5 pedal products by weight. Turns out, that subselects apply implicit Exists in a smarter way then WHERE clause. Subselects apply Exists not to the end result of the axis, but they can push it deeper, depending on the semantics of the MDX functions used to construct the set. I.e. instead of doing

```
Exists(TopCount([Product].[Product].[Product],5,Measures.ProductWeight), [Product].[Subcategory].[Pedals] )
```

subselects will actually do

```
TopCount(Exists([Product].[Product].[Product],[Product].[Subcategory].[Pedals]),5,Measures.ProductWeight)
```

For functions like Filter or Order it doesn't matter whether to do Exists before or after applying the function since the results are going to be the same, but it does matter for performance - the deeper Exists is pushed - the better performance is likely to be. Of course, query optimizer takes all this into consideration. And it will work correctly when there are as many nested functions as you want - i.e.

```
WITH MEMBER Measures.ProductWeight AS Product.Weight.CurrentMember.MemberValue
SELECT
Measures.ProductWeight on 0
,Filter(TopCount([Product].[Product].[Product],5,Measures.ProductWeight), ProductWeight > 170) on 1
FROM (SELECT [Product].[Subcategory].[Pedals] ON 0
FROM [Adventure Works])
```

Exists is going to be pushed to the deepest nested call here - i.e. into TopCount.

So it appears that subselect does the right thing, but WHERE clause doesn't, and, as we noted, most client tools do use WHERE and not subselects. Therefore, SP2 introduced additional change, to make implicit Exists between WHERE and axes to go as deep as subselect does - therefore the following query on SP2 returns good results

```
WITH MEMBER Measures.ProductWeight AS Product.Weight.CurrentMember.MemberValue
SELECT
Measures.ProductWeight on 0
,TopCount([Product].[Product].[Product],5,Measures.ProductWeight) on 1
FROM [Adventure Works]
WHERE [Product].[Subcategory].[Pedals]
```

---

## Performance of running sum calculations in SP2

_Published 2006-11-17 21:53 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/11/17/performance-of-running-sum-calculations-in-sp2.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/11/17/performance-of-running-sum-calculations-in-sp2.aspx))_

Since I started a series of blogs about AS specific changes in SP2, few people asked me to explain in more details some of the things covered in the [SP2 list of changes](http://download.microsoft.com/download/2/B/5/2B5E5D37-9B17-423D-BC8F-B11ECD4195B4/WhatsNewSQL2005SP2.htm). The most popular request so far was to explain performance optimizations for running sum calculations. I tried to delay that, because I am writing a article especially about running sums, but I decided not to wait until it is ready for two reasons. First, running sum can mean many different things - there are certainly many techniques how to do it. While I believe in my technique, other people believe in their techniques. Therefore the term "running sum calculations" is somewhat vague. The SP2 change helps some methods, but not the others. Secondly, the actual change in SP2 is in fact much broader then the narrow area of running sums. It's just that it is easiest to demonstrate it using some variation of running sum, but as we will see it helps in many other scenarios as well. Lastly, the article I am writing is getting kind of out of control, and I don't know when (or whether) I will finish it, so instead I can focus on something smaller.

For the purpose of the discussion, we will consider scenario where we need to sum up values from the very beginning of time up to the current moment. This scenario comes up a lot in inventory applications where we keep product movements (deltas) in the fact table, and need to sum up in order to get the inventory levels (although better design there is to take periodic snapshots and only sum up from the beginning of the snapshot - but this is subject for another discussion), or in the financial reports, where balance from one year rolls into the next year etc. In order for the reader to be able to replicate the results, we will use example off the Adventure Works cube. Normally, we would create an utility attribute (or utility dimension), but for simplicity, I will just use Week of Year attribute as if was utility attribute and put calculated members on it. The simplest and most straightforward expression for such running sum would be

```
Aggregate([Ship Date].[Date].[Date].MEMBERS.Item(0):[Ship Date].[Date].CurrentMember)
```

Note, that this expression only works correctly when the granularity in the [Ship Date] dimension is on the Date attribute. There are various ways how to ensure that this is always true, with the simplest and most natural one being setting the aggregation function of involved measures to be LastChild. But again, let's ignore these details, and just write our test queries to always have granularity on Date. The query that we are going to test this expression on should use a lot of cells to make measurements interesting. We will pick the following one:

```
WITH MEMBER [Ship Date].[Week of Year].RSum AS
Aggregate([Ship Date].[Date].[Date].MEMBERS.Item(0):[Ship Date].[Date].CurrentMember)
SELECT
[Ship Date].[Calendar].[Month].&[2003]&[8].children ON 0
,[Product].[Product Categories].[Subcategory].MEMBERS
*[Customer].[Country].[Country].MEMBERS
ON 1
FROM [Adventure Works]
WHERE ([Internet Sales Amount],RSum)
```

There are 6882 cells inside the cellset, but for each cell we aggregate anywhere from 762 to 792 cells, depending on the current member on Date. So there are total about 5.3 million cells being touched by this query. Running it on SP1 results in running time of 1 minute and 20 seconds. This is certainly slow. The throughput is only about 66000 cells per second. So, let's check out the promised improvements on SP2. Running the same query on SP2 now returns in 869 milliseconds or 6.6 million cells per second. This is about 100 times faster then SP1 and it is sure fast.

So let's talk about the nature of the change. In [one of my earlier blogs](http://sqlblog.com/WebLog/mosha/archive/2006/11/05/non_empty_behavior.aspx), we discussed how query optimizer can use bulk evaluators if MDX function supports it. Up until SP2, the Aggregate function (also Sum etc) could produce the bulk evaluator, but only under condition that the set that they were aggregating was independent to the query space. I.e. Aggregate over constant set, like { January, February, March } would always go through fast code, because no matter what the user puts on axes, the set is always the same. In our example, though, the set is not constant. It is a range set, where the left side of range is constant (always the first date in the dimension), but the right side of the range depends on the current member in Date attribute. Query optimizer then would look into the query space, and if it sees that the Date attribute is constant in the query (i.e. not used at all, or used in the WHERE clause), then Date.CurrentMember is constant as well, and bulk evaluator could work. In such scenarios, Aggregate works extremely fast even in AS2005 RTM and SP1. However, in our example we use [2003].August.Children on COLUMNS, so the Date.CurrentMember is not constant anymore. In SP2, the bulk evaluator of Aggregate and related functions was significantly improved. It still cannot do magic in most generic case, but it became much more intelligent than before. It, in fact, realizes, that there is no need to recompute every cell from scratch. The next day needs exactly same values as the previous day, plus just one cell value more. By choosing smartly the order in which cells are computed, the Aggregate's bulk evaluator reduces the O(N^2) problem to O(N) problem, and this gives huge performance improvement.

P.S. If there are other items on the SP2 list which you are particularly interested in - let me know, and I will try to cover them in the following blogs as well, although I don't promise anything :)

---

## Display Folders

_Published 2006-12-13 18:29 · Tags: ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/12/13/display-folders.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/12/13/display-folders.aspx))_

[Image: image](http://www.mosha.com/msolap/images/display_folders.png)Display Folders is one of those little features of Analysis Services 2005 which get many people excited. While I personally don't share this excitement, I can understand how display folders can make information more accessible by organizing different metadata objects such as hierarchies, KPIs, measures etc into logical structures. So we are going to take a deeper look into how display folders work, and what does it mean when the [client tool](http://www.mosha.com/msolap/util.htm) claims support for display folders.

Let's start with the following example, showing measures organized into several display folders. There are couple of interesting things to notice about this picture. First, the display folders can have hierarchies. For example, both Net Income and Statistical folders are children of Financial folder (resembling somewhat chart of accounts). Second, perhaps more interesting, the same measure can show up under more than one display folder. For example, YTD Sales show up both under Favorites and under KPIs folder, and Profit appears three times - under Favorites, KPIs and Net Income folders.

To see how this is done, let's first understand what display folders mean to AS server. As a matter of fact - they mean nothing to it. As far as AS server is concerned, DisplayFolder property of metadata object such as measure or KPI, or DisplayFolder calculation property of calculated member is just a string. AS server doesn't interpret this string in any way - it simply reports it back in the appropriate schema rowset, be it MEASURE_DISPLAY_FOLDER column in MDSCHEMA_MEASURES for measures and calculated measures, or KPI_DISPLAY_FOLDER column in MDSCHEMA_KPIS schema rowset. It is really up to the client application to correctly interpret this string and produce visual representation similar to the one captured in the Excel 2007.

So it seems like there must be a common documented convention on the structure of this string in order for all the client tools to be organize objects in display folders consistently. Unfortunately, I wasn't able to find single place in documentation which coherently explains it. For example, [description for MDSCHEMA_KPIS](http://msdn2.microsoft.com/es-es/library/ms126258.aspx) says:

> _A forward-slash (/) delimited categorization structure. Client applications use this structure to determine hierarchical presentation of KPIs. This structure is not enforced._

While the [description for MDSCHEMA_MEASURES](http://msdn2.microsoft.com/es-es/library/ms126250.aspx) claims

> _The path to be used when displaying the measure in the user interface. Folder names will be separated by a semicolon. Nested folders are indicated by a backslash (\\)._

It is interesting to note, that one of them mentions forward slash and another one backward slash. The "this structure is not enforced" comment probably refers to the fact that neither server's metadata manager nor AMO will do any validation on the string. The comment about semicolon refers to the fact that the DisplayFolder property can contain more than one - this is how same object can appear under multiple folders. For example the DisplayFolder property for Profit measure in the example above is

KPIs;Financial;Financial\\Net Income

So when the client application claims that it supports display folders, it is worth to check whether it supports forward slash, backward slash and semicolon in the display folder specification. Excel 2007 does it, but even built-in cube browser in BI Dev Studio has a little problem with organizing measures, by pushing the very first display folder on the list under the measure group name for physical measures.

---

## How to aggregate values as a product (multiplication) in MDX

_Published 2006-12-18 23:23 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2006/12/18/how-to-aggregate-values-as-a-product-multiplication-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2006/12/18/how-to-aggregate-values-as-a-product-multiplication-in-mdx.aspx))_

MDX has some built-in aggregation functions - Sum, Count, Min and Max. There is also an ubiquitous Aggregate function, which will aggregate values according to the current measure aggregation function, which also adds Distinct Count and all of the semiadditive measures. But what if we need to compute not the Sum, but rather the Product (Multiplication) of values. The example that we will look here is somewhat artificial, but it is done on Adventure Works cube, so it can be repeated. Let's assume that we need to multiply the weights from the leaves of the Organization hierarchy. We can easily extract these weights with following query:

```
with
  member Measures.Weight as [Organization].[Organizations].unary_operator
select
  {Measures.Weight} on 0,
  Descendants([Organization].[Organizations],,Leaves) on 1
from [Adventure Works]
```

What we would like to do now is to aggregate them as product (multiplication), i.e.

```
with
  member Measures.Weight as [Organization].[Organizations].unary_operator
  member Measures.ProductOfWeights as Product(Descendants([Organization].[Organizations].CurrentMember,,Leaves), Measures.Weight)
select {Measures.SumOfWeightLogs, Measures.ProductOfWeights} on 0
from [Adventure Works]
```

Unfortunately there is no MDX function called 'Product' which does such aggregation, but we can work around it. We just need to remember two math rules related to logarithms that we all learned in the 6th grade:

```
1. ln(a*b) = ln(a) + ln(b)
2. a = e^(ln(a))
```

Combining these rules we get the following:

```
a*b = e^(ln(a*b)) = e^(ln(a)+ln(b))
```

This equation allows us to convert multiplication into addition, which we can do easily with MDX's Sum function. So we need to compute logarithm at leaves, then Sum them up, and then use this Sum as exponent for power operator.

In order to do this we need to know two things:

**How to take logarithm in MDX**

This is a little tricky. Sure everybody knows that since OLAP Services 7.0 it was possible to use Log function inside MDX. In AS2005 it actually needs to be escaped and written as [Log], since the Log became a keyword in the parser. But it's just a little syntax thing, the real issue is that there are actually two different Log functions, and while they share the same name - they do different things ! Let's explain what's going on. Log is not a built-in MDX function. It is taken from either VBA or Excel. And both VBA and Excel export Log function. To disambiguate, we can use VBA![Log] and Excel![Log] respectively. The issue is that VBA![Log] function computes natural logarithm, i.e. base _e_. And Excel![Log] function computes decimal logarithm, i.e. base 10. We will use decimal logarithm alias from Excel - Log10 for three reasons

- It is easier to write 10^x than _e_^x in MDX, since instead of _e_ we would need to use approximation such as 2.718281828...
- The name Log10 disambiguates which base of logarithm we are using
- There is no need to write [Log10], since Log10 is not a keyword :)

**How to compute power in MDX**

It is not well publicized, but ever since OLAP Services 7.0, MDX always had a power operator. We already used its syntax a^b throughout the article. It is actually useful by itself for things like computing roots of the numbers. For example, one of the common questions - how to compute square root in MDX, since there is no SQRT function - can be answered by power operator. SQRT(x) = x^0.5

**Putting it all together**

Now, let's convert all this math to MDX.

```
a*b = 10^(log(a*b)) = 10^(log(a)+log(b))
```

applied to leaves of Organization becomes

```
with
  member Measures.Weight as [Organization].[Organizations].unary_operator
  member Measures.WeightLog as log10(Measures.Weight)
  member Measures.SumOfWeightLogs as Sum(Descendants([Organization].[Organizations].CurrentMember,,Leaves), Measures.WeightLog)
  member Measures.ProductOfWeights as 10^Measures.SumOfWeightLogs
select
  {Measures.ProductOfWeights} on 0
from [Adventure Works]
```

```

```

---

## Multiselect friendly MDX for calculations looking at current coordinate

_Published 2007-01-13 12:07_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/01/13/multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/01/13/multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate.aspx))_

Last year I wrote a blog about [Writing multiselect friendly MDX calculations](#writing-multiselect-friendly-mdx-calculations), which according to the statistics quickly became one of the most popular blog entries. In that blog we discussed how AS converts multiselect calculated members with Aggregate into sets in WHERE clause and how to code MDX expressions in order to avoid references to CurrentMember function, which fails when there is a set in the current coordinate. However, it is not always possible to avoid direct or indirect reference to CurrentMember. Let's take as an example calculations for the previous period described in the [Time calculations in UDM: ParallelPeriod](#time-calculations-in-udm-parallel-period) (another very popular post). ParallelPeriod function needs to have single member as a CurrentMember, because ParallelPeriod returns a single member. The same is true about many other MDX functions - PrevMember, Lag, Lead, Parent, Ancestors, Siblings, FirstChild, LastChild etc.

To demonstrate the issue, let's run couple of queries using [Prior Year Internet Sales Amount] calculated measure we developed in the the Time calculations post. To remind how it was defined, here is the relevant snippet of MDX Script:

```
CREATE [Prior Year Internet Sales Amount];

([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Date].MEMBERS) = ([Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year]));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Quarter].[Calendar Quarter].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Quarter].Lag(4));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Semester].[Calendar Semester].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Semester].Lag(2));
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Year].[Calendar Year].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar Year].PrevMember);
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Calendar Week].[Calendar Week].MEMBERS) = ([Measures].[Internet Sales Amount], [Ship Date].[Calendar by Weeks].Lag(53));

FORMAT_STRING([Measures].[Prior Year Internet Sales Amount]) = 'Currency';
```

If we will run the following query, where we multiselect August 7th and 8th 2003

```
select
{[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} on 0
from [Adventure Works]
where {[Ship Date].[Date].&[768],[Ship Date].[Date].&[769]}
```

Or more traditional one with calculated member doing Aggregate

```
with member [Ship Date].[Date].[Agg] as Aggregate({[Ship Date].[Date].&[768],[Ship Date].[Date].&[769]})
select
{[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} on 0
from [Adventure Works]
where [Ship Date].[Date].[Agg]
```

we will get the same error in the cell for [Prior Year Internet Sales Amount]:

_#Error MdxScript(Adventure Works) (656, 116) The MDX function PARALLELPERIOD failed because the coordinate for the 'Fiscal Year' attribute contains a set_

Since the [Ship Date].[Date] attribute has a set in the current coordinate, ParallelPeriod cannot operate. Fortunately, there is a solution in this case as well. The solution relies on the fact, that from the business logic of view multiselect and ParallelPeriod can be commuted, i.e. ParallelPeriod over set needs to be an Aggregate of ParallelPeriods. So what we want to do is to iterate over members of the multiselect set, compute ParallelPeriod for each one and aggregate the values. We already know that we can use EXISTING operator to extract the set of multiselect. Therefore the following line in MDX Script

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Date].MEMBERS)
  = ([Measures].[Internet Sales Amount], ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year]));
```

becomes

```
([Measures].[Prior Year Internet Sales Amount], [Ship Date].[Date].MEMBERS)
  = Sum(Existing [Ship Date].[Date].[Date].MEMBERS,(ParallelPeriod([Ship Date].[Fiscal].[Fiscal Year]), [Measures].[Internet Sales Amount]));
```

Now if we issue the query

```
with member [Ship Date].[Date].[Agg] as Aggregate({[Ship Date].[Date].&[768],[Ship Date].[Date].&[769]})
select
{[Measures].[Internet Sales Amount],[Measures].[Prior Year Internet Sales Amount]} on 0
from [Adventure Works]
where [Ship Date].[Date].[Agg]
```

We no longer get an error, instead we get correct answer - sum of August 7th and 8th in previous 2002 year. Unfortunately, this solution imposes some performance hit on the scenarios where there is no subselect. It, of course, still works correctly, since EXISTING operator returns a set with single member in it, and Sum works fine with set with only one element, but there is performance lost in computing the EXISTING and going through Sum machinery. This performance loss by itself isn't significant, but the problem is that the MDX expression became more complex - instead of single call to one function - ParallelPeriod there three functions now involved, and the query optimizer may have problems choosing the optimal execution plan when there are other calculations invoking this one.

Therefore, it is certainly a choice of cube designer - keep the simpler and more performance friendly expression, but accept that multiselect on the Time dimension will cause errors, or allow more functionality and enable multiselects on Time, but be prepared for slower performance in all cases.

---

## Performance of IIF function in MDX

_Published 2007-01-28 22:20 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/01/28/performance-of-iif-function-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/01/28/performance-of-iif-function-in-mdx.aspx))_

IIF is one of the most popular MDX functions, (this was proved by [these surveys](http://sqlblog.com/WebLog/mosha/archive/2006/11/29/popular_mdx_functions_as2005.aspx)). Yet, it can cause significant performance degradation, which is often blamed on other parts of the system. Many times it is simple to rewrite the MDX expression to get rid of IIF altogether, and other times it is possible to slightly change the IIF to increase performance. While I and others mentioned this fact several times in blog entries, forum postings etc, people keep using and using it (and using it wrong). What is worse, after seeing CASE operator in samples and BOL, people start using CASE instead of IIF. From the performance point of view, CASE is always worse than IIF, at least IIF is possible to optimize in some case, but never CASE. So I decided to dedicate special blog to go over IIF usage and demonstrate with examples how horrible it can be and how to fix it.

To make it easier to demonstrate this on standard Adventure Works cube, the examples are somewhat artificial, but it is not hard to imagine how real-life example would fit into the same pattern.

Let's assume that we want to compute 'Normalized Cost' measure, which is the same as Standard Product Cost measure, except for when there is no promotion, i.e. when Promotion Type is No Discount, it should be Freight Cost plus Standard Product Cost. Using the IIF function, the solution would look like following:

```
CREATE [Normalized Cost] =
  Iif( [Promotion].[Promotion Type].CurrentMember IS [Promotion].[Promotion Type].&[No Discount]
      ,[Measures].[Internet Standard Product Cost]+[Measures].[Internet Freight Cost]
      ,[Measures].[Internet Standard Product Cost]
  );
```

Let's test performance of this approach. To make the performance measurements non-trivial, we will also introduce into the query YTD-like calculation. The query that we are measuring will look the following then:

```
WITH
MEMBER Measures.[Normalized Cost] AS Iif(
  [Promotion].[Promotion Type].CurrentMember IS [Promotion].[Promotion Type].&[No Discount]
  ,[Measures].[Internet Standard Product Cost]+[Measures].[Internet Freight Cost]
  ,[Measures].[Internet Standard Product Cost])
MEMBER [Ship Date].[Date].RSum AS Sum([Ship Date].[Date].[Date].MEMBERS), SOLVE_ORDER=10
SELECT
 [Promotion].[Promotion Type].[Promotion Type].MEMBERS on 0
 ,[Product].[Subcategory].[Subcategory].MEMBERS*[Customer].[State-Province].[State-Province].MEMBERS ON 1
FROM [Adventure Works]
WHERE ([Ship Date].[Date].RSum, Measures.[Normalized Cost])
```

On my laptop, this query executed for 36 seconds. (Note, that we have included Promotion Type attribute on axis, in order for both formulas to participate in the query, and make it more difficult for query optimizer, although it actually doesn't matter here. The SOLVE_ORDER=10 is needed in order to prevent query optimizer to perform another optimization related to running sum which will mask inefficiencies of IIF. After all, we want to see the case where optimizer's tricks don't work, and IIF performs badly).

Now, we will use the fact, that if condition of IIF only looks at member coordinates and not at the cell values, it almost always can be rewritten using one or more SCOPE statements. In this simple, but common, case, single assignment is sufficient:

```
CREATE [Normalized Cost] = [Measures].[Internet Standard Product Cost];
([Promotion].[Promotion Type].&[No Discount], Measures.[Normalized Cost] =
  [Measures].[Internet Standard Product Cost]+[Measures].[Internet Freight Cost];
```

This is the proper way to put it inside MDX Script, but since the previous query was written using query calculated members, and there is no syntax for SCOPE or assignment statements inside query, we can for testing purposes translate SCOPE into WITH CELL CALCULATION clause. Our query will look then the following:

```
WITH
MEMBER Measures.[Normalized Cost] AS [Measures].[Internet Standard Product Cost]
CELL CALCULATION ScopeEmulator
  FOR '([Promotion].[Promotion Type].&[No Discount],measures.[Normalized Cost])'
  AS [Measures].[Internet Freight Cost]+[Measures].[Internet Standard Product Cost]
MEMBER [Ship Date].[Date].RSum AS Sum([Ship Date].[Date].[Date].MEMBERS), SOLVE_ORDER=10
SELECT
 [Promotion].[Promotion Type].[Promotion Type].MEMBERS on 0
 ,[Product].[Subcategory].[Subcategory].MEMBERS*[Customer].[State-Province].[State-Province].MEMBERS ON 1
FROM [Adventure Works]
WHERE ([Ship Date].[Date].RSum, Measures.[Normalized Cost])
```

This query is equivalent to the first one, but executes in 0.36 seconds - exactly 100 times faster ! The secret of why the second query is much faster is simple. Since SCOPE statement defines static subcubes on which formulas apply, the query optimizer is able to divide the space described by the query into two parts - one part where one formula applies, and another part, sliced by No Discount, where the second formula applies. Then query optimizer is able to apply bulk evaluation to both subspaces, and the results are computed lighting fast. (for more information about bulk evaluation, read [this article](http://sqlblog.com/WebLog/mosha/archive/2006/11/05/non_empty_behavior.aspx)). With IIF, no such division is possible, since query optimizer is not smart enough to understand that the condition inside IIF is static one. Therefore, query optimizer is afraid to choose the bulk evaluation plan, because it is afraid to compute too many unneeded cells. As we know, computing results cell by cell is much slower than doing computing all of them in bulk. Now, there are posts floating around newsgroups and forums about using magic "Cache Policy=9" in the connection string. Indeed, if it is used the first query completes under a second. But this is very dangerous path on step on. Cache Policy=9 forces query optimizer to choose bulk evaluation plan always and unconditionally. While in many cases (including this one), it is the best query plan, there are lots of cases when doing bulk evaluation is slower and less scalable. It is best to leave such decisions to the optimizer which one of dozens built-in execution plans should be applied to which subspace and which subexpression. Also, Cache Policy=9 is documented in BOL as reserved for future use, which means it is not officially supported, even though information about it leaked into the forums. It is only supported if it is recommended by the product support professional. It is our hope, that in the next version, query optimizer will become even more intelligent, and will be able to pick better execution plans automatically.

Now, as we mentioned above, IIF can only be replaced with SCOPE, if the condition considers only attribute coordinates, and not the cell values. So what if the condition needs to look at cell values ? While there is no general technique to battle with it, there are still some simple tips which can be applied. Let's consider the classic IIF of check for division by zero. I have [written on this subject before](http://sqlblog.com/WebLog/mosha/archive/2005/06/30/mdx_is_empty.aspx), but it was focused more on correctness aspects rather than on performance aspects.

Let's say we want to compute ratio of sales to cost.

```
CREATE Ratio = [Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount];
```

But we are concerned that when Internet Sales Amount is 0, we might get division by zero. In reality, in Adventure Works, Internet Sales Amount is never 0 inside fact table. It can be NULL, but since Internet Standard Product Cost is a measure in the same measure group, and neither one of them is nullable, then we know that whenever Internet Sales Amount is NULL, then Internet Standard Product Cost is NULL as well, and NULL/NULL is defined as NULL in MDX. So in our example there is actually no need to check anything in the first place - because there never will be division by zero ! To test performance of simple division, let's run the following MDX query. It doesn't make much sense to sum up ratios, but it is an easy way to force computation of division over huge set.

```
WITH
MEMBER Measures.Ratio AS [Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount]
MEMBER Measures.TestPerf AS SUM(
 ([Product].[Subcategory].[Subcategory].MEMBERS
 ,[Customer].[State-Province].[State-Province].MEMBERS
 ,[Customer].[Customer].[Customer].MEMBERS
 ,[Promotion].[Promotion Type].[Promotion Type].MEMBERS
 ,[Ship Date].[Date].[Date].MEMBERS), Measures.Ratio)
SELECT TestPerf ON 0
FROM [Adventure Works]
```

This query executed in only 0.1 second, and it is clear that it is because the bulk evaluation query plan was applied. Now, let's say that it was possible for Internet Sales Amount to become 0 for whatever reason (for example, 0's could happen in the fact table). Then, we would need to guard against it. But what should we return in case it could be division by zero ? This really depends on the business requirements now. Sometimes, the requirement is to return "NA" string. So the expression gets coded as following:

```
CREATE Ratio =
  IIF([Measures].[Internet Sales Amount]=0
  ,"NA"
  ,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount]);
```

Unfortunately, this is a poor choice both from performance and from functionality point of view. If any MDX expression will ever use Ratio, it runs at risk of performing arithmetic operations between numbers and string "NA", which in best case will trigger error "Invalid data types used in the operation", and in worst case may lead to the wrong results. Performance of such expression can degrade significantly. I won't even dare to run the original query here, but even running over reduced set

```
WITH
MEMBER Measures.Ratio AS
  IIF([Measures].[Internet Sales Amount]=0
  ,"NA"
  ,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount])
MEMBER Measures.TestPerf AS SUM(
  ([Product].[Subcategory].[Subcategory].MEMBERS
  ,[Customer].[State-Province].[State-Province].MEMBERS
  ,[Promotion].[Promotion Type].[Promotion Type].MEMBERS
  ,[Ship Date].[Date].[Date].MEMBERS), Measures.Ratio)
SELECT TestPerf ON 0
FROM [Adventure Works]
```

it still finishes only after 64 seconds (and the result is not good - it is empty, because of mixed operations between strings and numbers). So since some of the performance can be explained by operations on the strings, how about using 0 instead of "NA" ?

```
WITH
MEMBER Measures.Ratio AS
  IIF([Measures].[Internet Sales Amount]=0
  ,0
  ,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount])
MEMBER Measures.TestPerf AS SUM(
  ([Product].[Subcategory].[Subcategory].MEMBERS
  ,[Customer].[State-Province].[State-Province].MEMBERS
  ,[Promotion].[Promotion Type].[Promotion Type].MEMBERS
  ,[Ship Date].[Date].[Date].MEMBERS), Measures.Ratio)
SELECT TestPerf ON 0
FROM [Adventure Works]
```

This finishes in 35 seconds, which is a little better, but still not good. And if we will use the original query

```
WITH
MEMBER Measures.Ratio AS
  IIF([Measures].[Internet Sales Amount]=0
  ,0
  ,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount])
MEMBER Measures.TestPerf AS SUM(
  ([Product].[Subcategory].[Subcategory].MEMBERS
  ,[Customer].[State-Province].[State-Province].MEMBERS
  ,[Customer].[Customer].[Customer].MEMBERS
  ,[Promotion].[Promotion Type].[Promotion Type].MEMBERS
  ,[Ship Date].[Date].[Date].MEMBERS), Measures.Ratio)
SELECT TestPerf ON 0
FROM [Adventure Works]
```

We will get the famous error _#Error The expression contains a function that cannot operate on a set with more than 4,294,967,296 tuples._  
This error happens when some operation in MDX requires iteration over set which has more than 4GB tuples. Usually this occurs in the scenario, where "bad" calculation needs to be evaluated over huge set. We notice, that the crossjoin inside SUM is indeed huge - it covers more than 4GB tuples. And because our calculated member uses IIF, the bulk evaluation mode is not applied, and instead query processor has to iterate cell by cell over the entire set. There are more than 4GB tuples to iterate, therefore iteration fails. Fortunately, there is a simple solution for this case. Remember the discussion about sparse and dense spaces that we had in [this article](http://sqlblog.com/WebLog/mosha/archive/2005/12/06/multiplication_perf.aspx). Constant expression 0 is dense over any space, but constant expression NULL is sparse over any space. Therefore the simple change to use NULL instead of 0, lets query optimizer to use bulk evaluation mode, since it knows that the "then" branch of IIF is always trivially sparse (always contains no data)

```
WITH
MEMBER Measures.Ratio AS
  IIF([Measures].[Internet Sales Amount]=0
  ,NULL
  ,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount])
MEMBER Measures.TestPerf AS SUM(
  ([Product].[Subcategory].[Subcategory].MEMBERS
  ,[Customer].[State-Province].[State-Province].MEMBERS
  ,[Customer].[Customer].[Customer].MEMBERS
  ,[Promotion].[Promotion Type].[Promotion Type].MEMBERS
  ,[Ship Date].[Date].[Date].MEMBERS), Measures.Ratio)
SELECT TestPerf ON 0
FROM [Adventure Works]
```

This query now finishes in 0.1 seconds, which is sure indication that bulk evaluation was used. But let's go back to the business requirements. What if business users don't want to see NULL, what if they do want to see "NA" instead. Well, this kind of formatting is best done by FORMAT_STRING logic, which exists exactly for that purpose - format raw cell values into something nice to display to the end user. We can use FORMAT_STRING to convert NULLs ratios into "NA", as in following example:

```
WITH
MEMBER Measures.Ratio AS
  IIF([Measures].[Internet Sales Amount]=0,NULL,[Measures].[Internet Standard Product Cost]/[Measures].[Internet Sales Amount])
  ,FORMAT_STRING='#.#;;;NA'
SELECT
Measures.Ratio ON 0
,[Promotion].[Promotion Type].[Promotion Type].MEMBERS ON 1
FROM [Adventure Works]
```

In conclusion, my advice is to try to avoid IIF whenever possible, and if it is not possible to avoid, use it in such a way that bulk evaluation is possible. I also recommend to never use CASE clause for performance critical calculations.

---

## Averages, ratios, division by zero and NON_EMPTY_BEHAVIOR

_Published 2007-03-06 19:58 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/03/06/averages-ratios-division-by-zero-and-non-empty-behavior.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/03/06/averages-ratios-division-by-zero-and-non-empty-behavior.aspx))_

How to get averages and other ratio based MDX calculations demonstrate great performance ? I thought I covered this subject in great depth before, but I probably wasn't concise enough. Last week I was asked to help with performance to very big and important customer (who shall remain unnamed). When I arrived on site, I found the project staff to be very knowledgeable about Analysis Services and MDX. The model was designed following all the best practices, they have studied the [Performance Guide](http://download.microsoft.com/download/8/5/e/85eea4fa-b3bb-4426-97d0-7f7151b2011c/SSAS2005PerfGuide.doc) and implemented all the relevant changes. Yet they couldn't get a very simple MDX calculation of average to perform well in medium size Excel reports. They also studied all of my earlier blog on this subject ("[How to check if cell is empty](#how-to-check-if-cell-is-empty-in-mdx)", "[Budget Variance and NEB](#budget-variance---a-study-of-mdx-optimizations-evaluation-modes-and-non_empty_behavior)" and "[Performance of IIF](#performance-of-iif-function-in-mdx)" blogs), yet it wasn't working for them. We have found a solution which satisfied both the business needs and delivered great performance, so I thought I should share it, since it is such a common scenario.

The problem applies to pretty much any kind of ratio, but we will pick the example of average to make it more specific. Let's suppose, that we keep in the data warehouse two measures about the product sales - SalesAmount and SalesCount. Now we want to compute the SalesAverage, so the most straightforward way to do it in MDX Script would be:

```
Create SalesAverage = Measures.SalesAmount / Measures.SalesCount;
```

The careful designer, however, would be concerned about division by zero, so following all the best practices the more robust expression would seem to be:

```
Create SalesAverage = IIF( Measures.SalesCount = 0, NULL, Measures.SalesAmount / Measures.SalesCount );
```

Everything seems to be fine so far. But if we will put the SalesAverage measure into the report which crossjoins several attributes using NON EMPTY, we will find out that even though the result of the report is small, it still takes too long. This is, of course, a well known situation, and NON_EMPTY_BEHAVIOR performance hint is the usual way of dealing with it. So everybody's first impulse would be to define NON_EMPTY_BEHAVIOR either to Measures.SalesAmount or to Measures.SalesCount. But is it correct ?

_Before reading any further, it is strongly advised that the reader familiarizes himself with the section of [Performance Guide](http://download.microsoft.com/download/8/5/e/85eea4fa-b3bb-4426-97d0-7f7151b2011c/SSAS2005PerfGuide.doc) which explains NON_EMPTY_BEHAVIOR taxonomy._

The answer to this question is "it depends". It depends on how SalesCount was built and what it was built on. But first let's review what would happen when SalesCount has a value of 0. Then according to our expression, the SalesAverage is NULL. This violates the contract of the second taxonomy of NON_EMPTY_BEHAVIOR which states that calculated measure is NULL **if and only if** the measure defined as NON_EMPTY_BEHAVIOR is NULL. Here we violate the "and only if" part of this contract. Indeed, we got SalesAverage to be NULL while the base measure is not NULL - it is 0, which is different from NULL. Trying to force NON_EMPTY_BEHAVIOR here would result in undeterministic wrong results! The irony is that the other taxonomy of NON_EMPTY_BEHAVIOR is not as restrictive and only requires calculation result to be NULL if the expression of NON_EMPTY_BEHAVIOR is NULL. It is certainly my wish and desire that both taxonomies get unified and both not require the "and only if" part. Since this is not a very difficult change, I hope that this improvement will be implemented in the next version of Analysis Services. I would definitely vote for this feature on connect. Anyway, getting back to our problem that we have to solve with the current version. If SalesCount can never be 0, but only NULL, then we do not have a problem. If the SalesCount was defined as a measure with AggregationFunction=Count, counting transactions in the fact table - it seems to be safe. Even if it was defined as AggregationFunction=Sum on top of column in the fact table which never gets value of 0, then it is safe again. Unfortunately, in our case, the SalesCount measure could have values of 0 in the fact table.

One proposed solution to resolve this was to rewrite the MDX as following

```
Create SalesAverage = IIF( NOT IsEmpty(Measures.SalesCount) AND Measures.SalesCount = 0,
  0,
  Measures.SalesAmount / Measures.SalesCount );
```

This trick guarantees, that when SalesCount is equal to 0 (but not NULL), the ratio translates into 0, therefore it is safe to define NON_EMPTY_BEHAVIOR = Measures.SalesCount. However, the business people didn't accept such modification. They wanted the averages to be NULL and filtered out by NON EMPTY whenever SalesCount was either 0 or NULL.

Given that requirement, I proposed another solution.

1\. Go to DSV, and insert the named calculation which converted 0's in the fact table for SalesCount column to NULL

2\. Changed the source of the SalesCount measure to the named calculation created as step 1

3\. Changed SalesCount's NullProcessing property to 'Preserve' value

Making these changes ensured that SalesCount measure will never be 0 in the cube, since all the 0's were translated to NULLs and measure was set up to preserve these NULLs. Now finally it was OK to define NON_EMPTY_BEHAVIOR to be Measures.SalesCount.

But this is not the end of it. Now we notice that since SalesCount is never zero, we will never get division by zero. SalesCount still can be NULL though, and so we still have to deal with division by NULL. But while NULL behaves similarly to zero in arithmetic computations, they are not identical. The most important difference is that 0/0 results in undefined value #1.IND, but NULL/NULL results in NULL. Since SalesAmount and SalesCount come from the same measure group, when the transaction is missing from the fact table - both measures are NULL together, so we are in the NULL/NULL case. This leaves only scenarios when SalesCount is 0 in the fact table. But when the SalesCount is 0, the SalesAmount is 0 as well, since we can only get zero money if we sold zero items. Therefore doing the same trick in DSV named calculation and NullProcessing=Preserve, we get SalesAmount to be NULL always when SalesCount is NULL.

Therefore we don't even need to check for the division by zero, since it is always safe. The final MDX Script would be:

```
CREATE MEMBER CurrentCube.Measures.SalesAverage AS
  Measures.SalesAmount / Measures.SalesCount
  , NON_EMPTY_BEHAVIOR = Measures.SalesCount;
```

---

## Best practices for server ADOMD.NET stored procedures

_Published 2007-04-19 00:26 · Tags: performance, mdx, ADOMD.NET, stored procedure_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/04/19/best-practices-for-server-adomd-net-stored-procedures.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/04/19/best-practices-for-server-adomd-net-stored-procedures.aspx))_

In this article we will discuss some of the best practices around writing efficient Analysis Services stored procedures using server ADOMD.NET. These days there is plenty of information about writing efficient MDX - in books, whitepapers, blogs, forums etc. Just recently Microsoft released two documents - [Performance Guide](http://sqlblog.com/controlpanel/blogs/download.microsoft.com/download/8/5/e/85eea4fa-b3bb-4426-97d0-7f7151b2011c/SSAS2005PerfGuide.doc) and [Design Best Practices](http://www.microsoft.com/technet/prodtechnol/sql/bestpractice/olapdbpssas2005.mspx) (and I have seen another one, still in the works, which goes deeper into MDX internals than anything else previously published). But there is no similar information or resources about how to write stored procedures, which are the essential extensibility mechanism in Analysis Services. There is [Analysis Services Stored Procedures](http://www.codeplex.com/Wiki/View.aspx?ProjectName=ASStoredProcedures) open source project on CodePlex, which features plenty of source code for different stored procedures, but it is not easy for someone looking at it to extract best practices out of the code. This article's goal is to collect some of such best practices into single concise source.

**Always traverse set with iterators and avoid accessing tuples by index or getting count of tuples**

To demonstrate why this is important, let's pick a simple stored procedure which computes the sum of expression values over a set. It does exactly the same as built-in MDX function Sum, we will use it here because it is simple enough but illustrates the point well.

We will implement this stored procedure using two methods - IterSum will use tuple iterator and IndexSum one will access tuples by index.

```
        public decimal IterSum(Set InputSet, Expression Expr)
        {
            decimal sum = 0;
            foreach ( Tuple t in InputSet.Tuples )
            {
                sum += (decimal)Expr.Calculate(t);
            }

            return sum;
        }

        public decimal IndexSum(Set InputSet, Expression Expr)
        {
            decimal sum = 0;
            int c = InputSet.Tuples.Count;
            for (int i = 0; i < c; i++ )
            {
                Tuple t = InputSet.Tuples[i];
                sum += (decimal)Expr.Calculate(t);
            }

            return sum;
        }
```

Now, let's test the performance of these functions. We will start with the following simple queries:

```
with
set QuerySet as [Customer].[Customer].[Customer].MEMBERS
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IndexSum(QuerySet, 1)
select SprocSum on 0
from [Adventure Works]

with
set QuerySet as [Customer].[Customer].[Customer].MEMBERS
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IndexSum(QuerySet, 1)
select SprocSum on 0
from [Adventure Works]
```

We have chosen to use "1" as an expression in order not to spend time in retrieving data from the cube, but focusing purely on the performance of the stored procedure code (there is also another reason for this choice, explained later in the article). Both queries return immediately - just like everybody would expect. So far so good. Let's change queries a little bit and pass set directly instead of using named set:

```
with
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IterSum([Customer].[Customer].[Customer].MEMBERS, 1)
select SprocSum on 0
from [Adventure Works]

with
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IndexSum([Customer].[Customer].[Customer].MEMBERS, 1)
select SprocSum on 0
from [Adventure Works]
```

Now the first query still returns immediately, but the second one took 29 seconds ! Let's take it even further - we will add Filter(..., true) around the set, which pretty much does nothing semantically.

```
with
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IterSum(Filter([Customer].[Customer].[Customer].MEMBERS, true), 1)
select SprocSum on 0
from [Adventure Works]

with
member measures.SprocSum as ASSP.ASStoredProcs.SetOp.IndexSum(Filter([Customer].[Customer].[Customer].MEMBERS, true), 1)
select SprocSum on 0
from [Adventure Works]
```

The first query is still immediate, but the second one now raises to whooping 2 minutes 49 seconds !!!

What is going on here ? The short explanation is that not all set are equal as far as their internal implementation in Analysis Services goes. Some of them have efficient enumerators while other have less efficient enumerators and yet others have completely inefficient enumerators ! However, all sets have pretty reasonable iterators. To get more detailed explanation about set architecture in AS, I recommend reading Irina Gorbach's chapter 28 from the "[Microsoft SQL Server 2005 Analysis Services](http://www.amazon.com/dp/0672327821?tag=tser-20&camp=14573&creative=327641&linkCode=as1&creativeASIN=0672327821&adid=1RRKKGS4T6STX0CQRS7W&)" book, the explanation is at pages 513-514 in English edition, and in pages 577-579 in Russian edition (by the way, if you can get Russian edition - I recommend it over the English one - it is more complete, has deeper explanations and fixes most of the errors in the English edition).

But the lesson is clear - always iterate over set tuples using "foreach ( Tuple t in myset.Tuples )" construct, and avoid both Tuples.Count and Tuples[index] constructs. (There is also another reason - there is a bug with how tuples are created from access by index in tuples collection, and this bug can lead to internal exceptions in many scenarios). But what if you need to access the tuples in random order and/or more than once ? This leads us to the next best practice

**Cache cell values if you need to access them more than once or if you need to get data for all tuples of the set in random order**

The example that we will chose here will be implementation of Order(set, expr, BDESC) function. Sorting algorithms require in average _O(n\*log(n))_ accesses to array values for the array of _n_ elements, so clearly we will need to access tuple's data more than once. On top of it all sorting algorithms will touch data in pretty much random order related to their original positions. This is a classic scenario where caching makes sense. The code below demonstrates it.

```
01        private class TupleValue : System.IComparable
02        {
03            private Tuple _Tuple;
04            internal Tuple Tuple
05            {
06                get { return _Tuple; }
07                private set { _Tuple = value; }
08            }
09            private decimal _Value;
10
11            public TupleValue(Tuple t, decimal v)
12            {
13                _Tuple = t;
14                _Value = v;
15            }
16
17            public int CompareTo(object obj)
18            {
19                if (obj is TupleValue)
20                {
21                    TupleValue tv = (TupleValue)obj;
22                    return tv._Value.CompareTo(_Value);
23                }
24                throw new System.ArgumentException("object is not a TupleValue");
25            }
26        }
27
28       public Set Order(Set InputSet, Expression SortExpression)
29       {
30           List TupleValues = new List();
31
32           int i = 0;
33           foreach (Tuple t in InputSet.Tuples)
34           {
35               TupleValues.Add(new TupleValue(t, (decimal)SortExpression.Calculate(t)));
36               i++;
37           }
38
39           int cTuples = i;
40
41           TupleValues.Sort();
42
43           SetBuilder sb = new SetBuilder();
44
45           for (i = 0; i < cTuples; i++)
46           {
47               sb.Add(TupleValues[i].Tuple);
48           }
49
50           return sb.ToSet();
51       }
```

It seems a bit long, but the interesting code is quite short. Line 33 iterates through the set using tuple iterator, and on line 35 populates the cache of TupleValues, where TupleValue is a pair of Tuple and value of expression evaluated at it. Then at line 41 we call .NET built-in Sort method which uses TupleValue's implementation of IComparable interface at lines 19 through 24. Let's check how well this code executes. We will compare our stored procedure with built-in MDX function Order. We will sort a reasonable big set - 166,356 tuples. In order to measure the time spent on the server and not Management Studio trying to render in UI all these tuples, we will wrap Order with Count to return a single value.

```
with
member y as count(Order(
   [Customer].[Customer].[Customer].MEMBERS
  *[Product].[Category].[Category].MEMBERS
  *[Product].[Style].[Style].MEMBERS
, Measures.[Internet Sales Amount], BDESC))
select y on 0
from [Adventure Works]

with
member y as count(ASSP.ASStoredProcs.SetOp.[Order](
   [Customer].[Customer].[Customer].MEMBERS
  *[Product].[Category].[Category].MEMBERS
  *[Product].[Style].[Style].MEMBERS
, Measures.[Internet Sales Amount]))
select y on 0
from [Adventure Works]
```

The results are somewhat surprising. The built-in MDX function Order finishes in 40 seconds. And our stored procedure which does the same thing finishes in only 14 seconds ! We were able to beat internals of AS engine with our stored procedure (the reason we were able to outperform built-in Order is because of performance bug with MDX's Order. Normally stored procedure should never perform better than corresponding MDX function).

Caching is definitely a widely used technique to improve performance, but there are certain caveats to it. The developer should watch the size of the cache not to overflow beyond system limits. In the above implementation we cache liberally both Tuple object and its value, and this can add up to quite a lot of memory over huge sets. There are, of course, techniques to deal with this issue, but we won't discuss them here, since these techniques are well described in the literature dedicated to .NET programming.

Now, this stored procedure, even though it was faster than built-in Order, still took a while to execute - 14 seconds. What if user wasn't willing to wait that long. How do we ensure that it can be canceled immediately. This leads us to the next best practice

**Inject liberally "Context.CheckCancelled()" statement in the inner loops which do not call into server ADOMD.NET methods**

Context.CheckCancelled() is a method which raises "Server: The operation has been canceled" exception if the user has issued command on the session. It is very cheap - so cheap, that it is practically free. It can be put inside every inner loop in the stored procedure. However, it doesn't buy anything, if that inner loop already calls some server ADOMD.NET method. For example, the loop at lines 33-37 calls into several ADOMD.NET methods - it calls Next on the tuple iterator and Calculate on the expression object. Since both of these methods check for cancellation anyway, additional call to CheckCancelled is redundant. However, inside the code of List.Sort method, there are no more calls into server ADOMD.NET, since the data is cached. We cannot modify the code of List.Sort, but we still get called back from there into TupleValue.CompareTo method at line 17 - so it is a great candidate to insert call to Context.CheckCancelled.

But how much time we spent inside Sorting vs. populating the cache with data ? The only way to answer it - is to profile our stored procedure, and this leads us to the next best practice

**Integrate with AS Trace and SQL Profiler through the Context.TraceEvent method**

The best way to understand where the time is spent inside execution of MDX query is, of course, by inspecting various events in AS Trace through tool such as SQL Profiler. The server object model provides nice integration with trace through the Context.TraceEvent method. This method allows to inject "User defined event" into the trace, and provides for custom event subclass, integer and string data. We can write to trace before and after our two main loops in order to find out how much time we spend in each. So the code with both CheckCancelled and TraceEvents added will look like below:

```
01        private class TupleValue : System.IComparable
02        {
03            private Tuple _Tuple;
04            internal Tuple Tuple
05            {
06                get { return _Tuple; }
07                private set { _Tuple = value; }
08            }
09            private decimal _Value;
10
11            public TupleValue(Tuple t, decimal v)
12            {
13                _Tuple = t;
14                _Value = v;
15            }
16
17            public int CompareTo(object obj)
18            {
19                if (obj is TupleValue)
20                {
21                    Context.CheckCancelled();
22                    TupleValue tv = (TupleValue)obj;
23                    return tv._Value.CompareTo(_Value);
24                }
25                throw new System.ArgumentException("object is not a TupleValue");
26            }
27        }
28
29        public Set Order(Set InputSet, Expression SortExpression)
30        {
31            List<tuplevalue> TupleValues = new List<tuplevalue>();
32
33            Context.TraceEvent(100, 0, "Start getting data");
34
35            int i = 0;
36            foreach (Tuple t in InputSet.Tuples)
37            {
38                TupleValues.Add(new TupleValue(t, (decimal)SortExpression.Calculate(t)));
39                i++;
40            }
41
42            int cTuples = i;
43
44            Context.TraceEvent(100, cTuples, "Finish getting data for " + cTuples.ToString() + " tuples");
45
46            Context.TraceEvent(200, 0, "Start sorting");
47            TupleValues.Sort();
48            Context.TraceEvent(200, 0, "Finish sorting");
49
40            SetBuilder sb = new SetBuilder();
51
52            for (i = 0; i < cTuples; i++)
53            {
54                sb.Add(TupleValues[i].Tuple);
55            }
56
57            return sb.ToSet();
58        }
```

At line 21 we added CheckCancelled call, at lines 33 and 44 calls to TraceEvent to track start and finish of populating the cache - writing the number of tuples that went into cache, and at lines 46 and 48 - calls to TraceEvent to track time spent in sorting. The results can be seen in the following screenshot:

[Image: image](http://www.mosha.com/msolap/images/sproc_trace.PNG)

The important column here is CurrentTime - it is the one which allows us to calculate how much time was spent where. As expected - all the time was spent getting the data and populating the cache, and sort itself was instantaneous. Tracing is a great way to get insight into execution, but for performance reasons it should be kept out of the inner loops, and perhaps some of it even disabled in the release version.

Well, we are down to the last best practice, which is

**Use the appropriate ImpersonatioInfo on the assembly for right balance between security and performance**

ImpersonationInfo property of the assembly tells AS what principal should be impersonated when the stored procedure code is executed. In other words it determines the content of the thread token during stored procedure execution. The security implications of ImpersonationInfo are well understood. But what about performance implications - are there any ? In fact there are. When stored procedure calls into server ADOMD.NET method, the real server code gets execution. This code may read from files, create new threads and do all kinds of things that server needs to do in order to get data or perform the requested operation. Every time server codes interacts with OS, the OS checks the current thread token to determine the access rights. If the current thread token would remain the one under which stored procedure was executing - there is high likelihood that OS related operations will fail, because the user that was impersonated probably don't have permissions to read server data files etc. Therefore, every time there is a call from stored procedure to ADOMD.NET, it first must revert the currently impersonated thread token to the server, and before returning control back to the stored procedure - set it back. These transitions do take their time, although differences in time vary between different impersonation modes, system and network configurations, security settings etc. It is safe to say though, that the only impersonation mode which is free of such transitions is ImpersonateServiceAccount, since it essentially tells AS to use the same thread token both inside server code and inside stored procedure code. While from security point of view ImpersonateServiceAccount seems to be least safe, it must be considered in combination with assembly's PermissionSet. When PermissionSet is set to Safe, the ImpersonationInfo is not very important, because PermissionSet=Safe guarantees that the stored procedure cannot go outside of server's sandbox anyway - it cannot touch file system or network by itself, it cannot interact with OS etc. So unless stored procedure requires more broad PermissionSet, it is usually OK to use ImpersonationInfo=ImpersonateServiceAccount. Certainly this is true with all the examples in this article. But, of course, each case should be considered separately in order to ensure secure environment.

---

## How to get the today's date in MDX

_Published 2007-05-23 11:39 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/05/23/how-to-get-the-today-s-date-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/05/23/how-to-get-the-today-s-date-in-mdx.aspx))_

The question in the title of this post is a popular one. There are many scenarios, where it is desirable to navigate to the member of the Time hierarchy which corresponds to the current day, month or year. Sometimes, there is a desire to set the default member to be aligned with the current date. It is especially relevant, when the Time dimension contains non aggregatable attribute, such as Year (i.e. there is no member 'All Years'). By default, Analysis Services sets the default member to one of the years, but which one is undefined. So rather then override it with static member such as [Time].[Year].[2005], one may want to point to the current year. Another common scenario is around KPICurrentTime property, which is often set to today's day. Or, perhaps, calculations in the cube need to refer to today's date etc.

Usually, when this question is asked, the typical answer involves calls to VBA functions Now() or Date() combined with some clever formatting (which usually requires additional VBA functions such as Format, CStr, CDate, Month, Year, Quarter, Day etc) to build a string which looks like either fully qualified or even unique member name and then feed it to StrToMember MDX function. While these solutions do usually work, I am not fond of them. Building manually an unique member name goes against the spirit of MDX, since unique names are provider specific and have no specific format. But even building fully qualified member name is dangerous, especially in solutions which freely use ampersand sign (&) as a prefix for member key - certainly undocumented behavior. Finally, I really dislike StrToMember function for many reasons. For the havoc it wrecks in the query optimizer, for the unpredictable caching guarantees, for the very dynamic binding by means of reparsing its input.

The alternative that I propose is instead of trying to build a member name in the specific format - scan the members for the match with current date. Let's demonstrate this with the examples from Adventure Works. We will perform the following steps:

1\. Obtain today's date using VBA!Date function

2\. Since this article is written in 2007 and Adventure Works's Time dimension goes only as far as 2004, we will go 4 years back using DateAdd function, to get into year 2003.

3\. Go over all the days and look for one which has MemberValue the same as today's (four years ago) date. In properly designed Time dimension, the Date's member value will be of type DateTime.

4\. There should be no more than one tuple in the result set if the Time dimension was properly design, so take the first tuple of the set, which will be the desired member, or NULL if the result set came empty.

The MDX expression which does it will look the following:

_Due to a bug in the blogging software, the literal Date in square brackets cannot be used in the blog post, therefore here and later I replaced it with [Date\_] instead. If you will be trying these examples, please change it back by removing \_._

```
Filter([Date_].[Calendar].[Date_], [Date_].[Calendar].MemberValue = vba!dateadd("yyyy", -4, vba![Date_]())).Item(0)
```

Or to use it in MDX query to see results

```
select {} on 0
,Filter([Date_].[Calendar].[Date_], [Date_].[Calendar].MemberValue = vba!dateadd("yyyy", -4, vba![Date_]())) on 1
from [Adventure Works]
```

There aren't many days in the Time dimension. Even if we kept 10 years in the cube, there would be no more than 3660 days. Running Filter over such a small number of members is instantaneous. However, we do note, that for every single day we call VBA function, which seems redundant, since the the current date is a constant. Moreover, it is somewhat dangerous, since if we were to run this query in the evening, at 11:59pm, the result of VBA!Date function could change in the middle of execution ! To prevent that the query can be rewritten as

```
with member Measures.Today as vba!dateadd("yyyy", -4, vba![Date_]())
select {} on 0
,Filter([Date_].[Calendar].[Date_], [Date_].[Calendar].MemberValue = ([Date_].[Calendar].[All Periods],Today)) on 1
from [Adventure Works]
```

this is quite a common trick - shift coordinate to constant member (i.e. All Periods) in order to make Filter to request same coordinate - ([Date\_].[Calendar].[All Periods],Today) for every iteration. This way the hope is that it will be computed only first time, and cached afterwards. Even better way to do it is to write

```
with member Measures.Today as vba!dateadd("yyyy", -4, vba![Date_]())
select {} on 0
,Filter([Date_].[Calendar].[Date_], [Date_].[Calendar].MemberValue = Root(Today)) on 1
from [Adventure Works]
```

Here, by using Root(Today) we shift coordinates in all dimensions and attributes to the constant, so even if we had more axes in the query, or other coordinate shifting calculations, they won't matter, and VBA!Date would be called only once.

Similar trick can be done also inside MDX Script. It relies on the fact that named sets are static and computed only once. Therefore, the MDX Script could contain the following line:

```
CREATE HIDDEN TodayDate = vba!dateadd("yyyy", -4, vba![Date_]());
CREATE SET Today AS Filter([Date_].[Calendar].[Date_], [Date_].[Calendar].MemberValue = ([Date_].[Calendar].[All Periods],TodayDate));
```

And afterwards, whenever we need to reference today's date - we would use Today.Item(0), or even shorter notation of Today(0).

The catch here is that evaluated MDX Script is cached, so unless there is some sort of refresh to the cube, the named set Today won't change from day to day and will become outdated. But as long as new data is loaded into cube daily - it will be OK, since any kind of processing will trigger reevaluation of MDX Script.

Yet another solution for the scenarios where application cannot depend on the specific MDX Script, is to use stored procedures. While it won't be as performant as previous one, it could be more universal.

Below is the code of stored procedures which returns today's day:

```
        public Member GetToday(Level lvl)
        {
            // Get today's date from the system
            System.DateTime today = System.DateTime.Today;
            System.DateTime fouryearsago = today.AddYears(-4);

            // The only way to get set out of the level. Direct cast won't work
            Expression lvlexp = new Expression(lvl.UniqueName);
            Set lvlset = (Set)lvlexp.CalculateMdxObject(null);

            // Build the string in the form
            // [Date_].[Calendar].[Date_].MemberValue = CDate("5/21/2007")
            Expression exp = new Expression(
                    lvl.ParentHierarchy.UniqueName
                +   ".MemberValue = CDate(\""
                +   fouryearsago.GetDateTimeFormats('d')[0]
                +   "\")");
            Set filterset = MDX.Filter(lvlset, exp);

            // Iterate only one step - this is better then checking
            // the count and indexing the 0's item
            foreach (Tuple t in filterset.Tuples)
                return t.Members[0];

            // If today's date wasn't found - return NULL member
            // Since Member object doesn't have ctor - this is the only way
            Expression nullmbr = new Expression("NULL");
            return (Member)nullmbr.CalculateMdxObject(null);
        }
```

Due to several limitations of AdomdServer object model, there is an excessive use of Expression object in the code above. It could've been much simpler if the Member object exposed MemberValue property, because then none of the dynamically built expressions would've been needed, and CDate wouldn't have to be evaluated over and over again. Simple loop over lvl.GetMembers() comparing value of today variable with Member.MemberValue would've done the job. Alas, not in current version. The typical call to such sproc would look like

```
select {} on 0
,ASSP.ASStoredProcs.Util.GetToday([Date_].[Calendar].[Date_]) on 1
from [Adventure Works]
```

The sproc requires passing the level as its argument, but this can be improved too. The version below finds the Day level in the cube automatically:

```
        public Member GetToday()
        {
            CubeDef cb = Context.CurrentCube;
            Dimension timedim = null;
            foreach (Dimension dim in cb.Dimensions)
            {
                if (dim.DimensionType == DimensionTypeEnum.Time)
                {
                    timedim = dim;
                    break;
                }
            }

            if (null == timedim)
                throw new System.ArgumentException("No Time dimension in the cube");

            foreach (Hierarchy h in timedim.Hierarchies)
            {
                foreach (Level lvl in h.Levels)
                {
                    if (lvl.LevelType == LevelTypeEnum.TimeDays)
                        return GetToday(lvl);
                }
            }

            throw new System.ArgumentException("No Day level in the Time dimension");
        }
```

This sproc will work with the simpler call, like this one

```
select
{} on 0
,ASSP.ASStoredProcs.Util.GetToday() on 1
from [Adventure Works]
```

However, in cube like Adventure Works which have multiple Time dimensions, sproc will return member from the random one. Also, it turns out that there is a slight mismatch between AMO attribute types and ADOMD.NET level types, so marking Date attribute with type 'Date' in AMO will translate into type 'Regular' in ADOMD.NET. (And Adventure Works cube has a small bug, the level that gets marked with Day type is the 'Day Name' which really should be marked as DayOfWeek type).

So we saw several different methods of determining the current date through MDX. But none of them is ideal. They all rely on the non-deterministic VBA functions such as Now and Date, which can have really bad caching implications. So the best solution, which is also the simplest one in terms of MDX, is to have a dedicated process, which will update MDX Script daily with the following line:

```
CREATE SET Today AS { [Date_].[Calendar].[Date_].[May 21, 2003] };
```

Where the name of today's date is hardcoded and changed every day. This will have the best performance, but it will also add a little management burden on the cube maintainer.

---

## I need your help or how to make multiselect work seamlessly in MDX

_Published 2007-05-23 19:46_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/05/23/i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/05/23/i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx.aspx))_

This post is unusual for me. In this post I am not going to give information to my readers. I am going to ask my readers to give information to me. For quite a some time now I have been looking into problem of interaction between MDX calculations and multiselect. Multiselect is a feature of pretty much every single OLAP client tool, where the user decides to slice not by single hierarchy member, but by several members. The way different client tool generate MDX for the multiselect differs (query calculated member with Aggregate, sets in WHERE clause, subselects etc) and each method has advantages and drawbacks, but this post isn't about how to write MDX SELECT statement to express multiselect in the best way. It is about the fact that each one of these methods breaks in one form or another when the query touches a cell using huge class of MDX calculation, specifically the ones which reference implicitly or explicitly CurrentMember property of the hierarchy by which multiselect is done. Sometimes it is possible to do something about it, and I even have written couple of blogs on the subject: "[Writing multiselect friendly calculations](#writing-multiselect-friendly-mdx-calculations)" and "[Multiselect friendly MDX for calculations looking at current coordinate](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate)". However, the methods I describe in these posts are cumbersome, not universal (i.e. don't solve all the scenarios) and hurt performance even when multiselect is used. Additionally, these methods don't address scenarios which are not pure multiselect, but in related functionality, such as Visual Totals and Custom Grouping. Lastly, most of these methods are useless when the queries are generated by Excel 2007 - which is a pity, because Excel 2007 compared to the previous versions of Excel is hands down the best OLAP browser, and according to OLAP Survey, Excel is the most popular client tool for Analysis Services.

This situation bothered me, and I was thinking about solution which would satisfy the following requirements:

1\. Users should not change the existing calculations to work with multiselect, (or change very little). Ideally, the calculation author should not even think how his formula will work in the presence of multiselect - it should just work. The tricks with EXISTING & Co are too complex and unacceptable.

2\. Performance should not be affected in the scenarios when there is a single member select. The performance in the scenarios with multiselect should be better or equal to the sum of performances for single member cases which compose the multiple member select.

3\. The solution should work in any client tool regardless of how it generates MDX SELECT statement to implement multiselect. The results should be the same across all client tools.

4\. The same solution should also address Visual Totals and Custom Grouping scenarios

These are not easy requirements to satisfy, but I believe it have found solution which would address all of them. I have checked all of the examples that I am aware of for calculations that fail today in the presence of multiselect, and all of them seem to be resolved with the solution I am thinking about. However, my collection of examples is far from complete, and this is something I need from the readers of my blog: Send me all the MDX calculations that you have which fail today with multiselect. You can either leave them in the comments of the blog, or send them me by email, or leave me your email address for me to contact you etc. I need as many different scenarios as I can get and in short amount of time to validate my approach. The sooner I can get more scenarios - the better. I really appreciate everybody's help on this. I have to apologize upfront, that I won't be able to share the progress of my investigation until I don't know when. At least several months if not more. But as soon as it will be OK to share the status - I will do it. Even if the status will be 'Sorry - nothing came out of it'. Thanks again for your help, and looking forward for your examples !

---

## Counting Days in MDX

_Published 2007-05-27 18:15 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/05/27/counting-days-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/05/27/counting-days-in-mdx.aspx))_

Time dimension is special in OLAP. Many MDX functions usually only make sense when applied to Time dimension (PrevMember, Lag, ParallelPeriod, PeriodsToDate, ClosingPeriod etc); semiadditive measures work differently with Time etc. Today, however, we will talk about much simpler subject - counting number of days in the currently selected period. There are all kinds of uses for this metric, for example computing averages over time (this is usually interesting in inventory applications to get average level of inventory). For this article we will use Adventure Works cube and compute average of [Internet Sales Amount] over [Ship Date] dimension. We could say that really for computing averages over time, one should use AverageOfChildren semiadditive measure. This is true with two caveats. First, semantics of AverageOfChildren semiadditive aggregation with respect to treating NULLs is the same as with Avg function - i.e. it will not count days which had no sales, and if we wanted to count such days, then AverageOfChildren won't work. Secondly AverageOfChildren is available only in Enterprise Edition. Lastly knowing number of days (or other time periods) in the currently selected time is useful in other calculations as well, we use average because it is simple enough, yet illustrative for our goals.

The simplest and most straightforward way to calculate the number of days in current date would be

Count(Descendants([Ship Date].[Calendar], [Ship Date].[Calendar].[Date\_]))

Now using this calculation we can also calculate other metrics such as Sales per Day etc. Let's see it work in the following query

```
WITH
 MEMBER Measures.[Number Of Days] AS Count(Descendants([Ship Date].[Calendar], [Ship Date].[Calendar].[Date_]))
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
, DrillDownMember(
   DrillDownMember(
    DrillDownMember(
     DrillDownMember([Ship Date].[Calendar].[All Periods], [Ship Date].[Calendar].[All Periods])
     ,[Ship Date].[Calendar].[Calendar Year].&[2003])
    ,[Ship Date].[Calendar].[Calendar Semester].&[2003]&[1])
   ,[Ship Date].[Calendar].[Calendar Quarter].&[2003]&[2])
  ON 1
FROM [Adventure Works]
```

This query shows sales, number of days and sales per day for the report where the user drilled down to year 2003, first semester, second quarter to show months of April, May and June. Works great. But the problems start if the user wants to see SalesPerDay metric not for the entire Q2 and not for individual months, but for combination of April and May. The operation widely known as multiselect.

```
WITH
 MEMBER Measures.[Number Of Days] AS Count(Descendants([Ship Date].[Calendar], [Ship Date].[Calendar].[Date_]))
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
FROM [Adventure Works]
WHERE {[Ship Date].[Calendar].[Month].&[2003]&[4],[Ship Date].[Calendar].[Month].&[2003]&[5]}
```

Both number of days and sales per day show familiar error '_Query (2, 45) The MDX function DESCENDANTS failed because the coordinate for the 'Month Name' attribute contains a set_'. The piece '_Query (2, 45)_' tells us that the problem is in the query at line 2, column 45. That's in the definition of the [Number of Days] calculated member during the call to the Descendants function (we knew that already from the error text, just in case if there were more than one Descendats function there, we know which one failed). I have written about this particular problem before in the article "[Writing multiselect friendly MDX calculations](#writing-multiselect-friendly-mdx-calculations)". Using the techniques described in that article we could rewrite the definition of the calculated member to replace Descendants function with EXISTING operator. The result will look like following:

```
WITH
 MEMBER Measures.[Number Of Days] AS Count(EXISTING [Ship Date].[Calendar].[Date_])
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
FROM [Adventure Works]
WHERE {[Ship Date].[Calendar].[Month].&[2003]&[4],[Ship Date].[Calendar].[Month].&[2003]&[5]}
```

Now it doesn't fail and returns correct result for both number of days and sales per day. So are we happy ? No, we are not happy, because not all of the problems are solved. And I am not even talking now about performance hit that we take by replacing Descendants with EXISTING. Given the fact that the Time dimension is usually very small (i.e. 10 years will require no more than 3660 days, which is tiny as far as Analysis Services cares), the performance difference is not going to be very significant. I am talking about how basic scenarios which require either visual totals or custom grouping are going to be broken in more fundamental way than multiselect.

Let's go back to our first query where we drilled down to 2003, Quarter 3. Now, let's say we want to hide month of June as if it didn't exist, and see how the results for Q3, and the entire year 2003 change. This is so called visual totals mode, and Excel always turned it on by default. Other tools such as OWC also allow it. There are many different ways how visual totals can be implemented - either by using 'Default Visual Mode' connection string property, or by using VisualTotals MDX function or by using subselects or CREATE SUBCUBE statement - it doesn't matter. At the end of the day all of them achieve the same thing. Let's see how our query would look like in this scenario:

```
WITH
 MEMBER Measures.[Number Of Days] AS Count(Descendants([Ship Date].[Calendar], [Ship Date].[Calendar].[Date_]))
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
,  VisualTotals(
    Except(
     DrillDownMember(
      DrillDownMember(
       DrillDownMember(
        DrillDownMember([Ship Date].[Calendar].[All Periods], [Ship Date].[Calendar].[All Periods])
       ,[Ship Date].[Calendar].[Calendar Year].&[2003])
      ,[Ship Date].[Calendar].[Calendar Semester].&[2003]&[1])
     ,[Ship Date].[Calendar].[Calendar Quarter].&[2003]&[2])
    ,[Ship Date].[Calendar].[Month].&[2003]&[6])
   )
   ON 1
FROM [Adventure Works]
```

Here we hide June by using Except, and then wrap everything in the VisualTotals call to get visual totals. The results are pretty bad. While the physical measure [Internet Sales Amount] works absolutely correctly in the presence of visual totals and shows only sales of April and May, the calculated measures completely ignore it. I.e. the [Number of Days] still shows 91 even though it should be 61. What's worse, the SalesPerDay metric ends up completely fubared as a result of it. After all it is division of [Internet Sales Amount] by [Number of Days]. So we divide something which took visual totals into account by something that didn't. The result is neither donkey nor orange. The number simply doesn't make any sense. At least with multiselect we got an error - so the user didn't get the result he wanted, but he also didn't get wrong result either. He got an error, so he knew something was wrong. Here user gets wrong result without any warning. How does he know it is wrong ? And changing the expression to use EXISTING isn't going help - the result will stay the same. There is a fundamental problem here. With multiselect, the current coordinate reflects it, so MDX expressions can detect presence of multiselect. But visual totals are stealth. It is impossible to detect them directly from MDX, one can only watch their side effects. Generally speaking it is a hard problem, but [some people think about solution and you can help](#i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx) !

Luckily, in this particular case there is something that can be done. There is a solution for counting number of days in the current time period. And unlike with some other problems, this solution is actually very elegant. And it also solves some other problems. And it has best performance. And it doesn't require any MDX ! This may sound like magic, but it is true. The solution is actually quite simple, and it was discovered by many people independently. In particular, Vladimir Chtepa is known for popularizing it in Internet forums. The trick is to create new measure group, which will have only one dimension - Time, and a measure with Aggregation Type 'Count' bound to the Day attribute of Time dimension (or any other attribute if we need to count something different from days). The most important setting on this new measure group is to leave IgnoreUnrelatedDimensions=true - this will allow to use this measure across any other dimension in the cube. Let's call this measure [Number Of Days] and see how our queries perform with it.

Both

```
WITH
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
FROM [Adventure Works]
WHERE {[Ship Date].[Calendar].[Month].&[2003]&[4],[Ship Date].[Calendar].[Month].&[2003]&[5]}
```

And

```
WITH
 MEMBER Measures.SalesPerDay  AS [Measures].[Internet Sales Amount] / Measures.[Number Of Days]
SELECT
{[Measures].[Internet Sales Amount], Measures.[Number Of Days], Measures.SalesPerDay} ON 0
,  VisualTotals(
    Except(
	  DrillDownMember(
		DrillDownMember(
			DrillDownMember(
			  DrillDownMember([Ship Date].[Calendar].[All Periods], [Ship Date].[Calendar].[All Periods])
			  , [Ship Date].[Calendar].[Calendar Year].&[2003])
			, [Ship Date].[Calendar].[Calendar Semester].&[2003]&[1])
		, [Ship Date].[Calendar].[Calendar Quarter].&[2003]&[2])
	  , [Ship Date].[Calendar].[Month].&[2003]&[6])
	)
   ON 1
FROM [Adventure Works]
```

now work fine and return correct results. But there are more advantages to this approach

\* If we need to compute not just number of days, but something more sophisticated, like number of non-holidays - this can be easily done. Just add another measure into the measure group, with AggregationType Sum, and put the value '1' for the days which are considered to be non-holidays and NULL for the days which are holidays.

\* It works great with multiple Time dimensions and Role playing dimensions. Indeed, in Adventure Works we have 3 different role playing Time dimensions. By using all of them in the measure group, we will get single measure [Number Of Days] to correctly show the number of days regardless by which Time dimension user slices. With calculated measures approach, different calculated measures need to be created per Time dimension.

\* Performance is the best there can be, because now [Number Of Days] is a real measure which is precomputed during processing.

\* In addition to multiselect and visual totals, other scenarios such as custom grouping and sliced local cubes - all work correctly.

---

## Counting 'in-flight' events in MDX

_Published 2007-06-01 19:20 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/06/01/counting-in-flight-events-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/06/01/counting-in-flight-events-in-mdx.aspx))_

Time dimension has special meaning in OLAP and DW. The classic problems involve looking at previous period, parallel period, computing moving averages and running sums. Today we will look into less common, but nevertheless interesting problem of 'in-flight' events. This scenario arises when there is more than one date/time attribute associated with the fact. For example, for the marketing campaign we can have creation date, start and end date for the campaign; for airplanes there is departure and arrival time; in Adventure Works for each order we track order creation date, order shipping date and order delivery date. Now, we can put role playing dimensions for Time, and include all of them in the cube. This allows slicing by any one of them and analysis such as - how many orders were created on particular date or date range, how many orders shipped on particular date or date range, how many orders were delivered on particular date or date range etc. We could also load into the cube interesting metrics such as how long did it take to between order shipped until it was delivered etc. But what this article is going to discuss is the following question: On any particular date or date range how many orders are in-delivery, i.e. they were already shipped but weren't delivered yet. We will use Adventure Works cube as an example. Let's start with the report where we want to see how many orders were in-delivery from May 5th 2003 to May 9th 2003. In order to find such orders, we need to look at the orders which had Ship date prior to May 9th, but Delivery date post May 5th. Both of these sets can be written using Range operator:

Ship dates prior to May 9th - NULL : [Ship Date].[Calendar].[Date\_].[May 9, 2003]

Delivery dates post May 5th - [Delivery Date].[Calendar].[Date\_].[May 5, 2003] : NULL

Since we want to apply both conditions together, we should just CrossJoin them together (it is equivalent of logical AND operator). Now if we put this set into WHERE clause of the MDX SELECT statement, we will get only data which satisfy our requirements:

```
SELECT Measures.[Internet Transaction Count] ON 0
FROM [Adventure Works]
WHERE (NULL : [Ship Date].[Calendar].[Date_].[May 9, 2003], [Delivery Date].[Calendar].[Date_].[May 5, 2003] : NULL)
```

Let's discuss the performance of this query. It may look like the query will have to touch a lot of data, because the conditions Ship Date \< May 9th and Delivery Date > May 5th cover large set of dates. However, we apply both conditions together, and Analysis Services uses bitmap indexes which will be intersected. Therefore the amount of data to be scanned and therefore the performance of the query directly depends on how big the date range is. It will be the best if we are looking at single day, and it will be the worst if we are looking at all years, because in the later case it will have to scan pretty much the entire fact table.

The query above worked fine, but it had the date range hardcoded. What if we wanted to create a calculated measure which will count number of in-delivery orders dynamically. In order to do that, we need to use another Time dimension relative to which we will calculate this metric. Let's suppose that we will pick order creation date dimension for that purpose. If user has chosen the whole year - we will define date range from the beginning of the year to its end. If it is quarter - then from the beginning of the quarter to the end etc. The MDX functions which allow us to navigate to the beginning and end of arbitrary time period are OpeningPeriod and ClosingPeriod respectively. I.e. to get the first day of the period we will use OpeningPeriod([Date\_].[Calendar].[Date\_]) and to get the last day we will use ClosingPeriod([Date\_].[Calendar].[Date\_]). Now we know the days of the interval, but we need to translate them from [Date\_] dimension to the corresponding days in [Ship Date] and [Delivery Date] dimensions. The best way to do it in the properly designed Time dimension when the keys are unique inside the level (i.e. when the hierarchy is natural) is to use LinkMember function. LinkMember maps members using their keys. If the keys are not unique in the level (i.e. when the hierarchy is unnatural), the result is unpredictable. Luckily our Calendar hierarchy is OK, so we can use LinkMember(ClosingPeriod([Date\_].[Calendar].[Date\_]),[Ship Date].[Calendar]) to get to the last day of the selected time period in [Ship Date] dimension, and LinkMember(OpeningPeriod([Date\_].[Calendar].[Date\_]),[Delivery Date].[Calendar]) to get the first day of the selected time period in [Delivery Date] dimension.

Finally, we need to run Aggregate over the CrossJoin similar to one in the first report. So it seems like the following expression will work

```
Aggregate(
 CrossJoin(
   NULL:LinkMember(ClosingPeriod([Date_].[Calendar].[Date_]),[Ship Date].[Calendar]),
   LinkMember(OpeningPeriod([Date_].[Calendar].[Date_]),[Delivery Date].[Calendar]):NULL
 ), Measures.[Internet Transaction Count]
)
```

However, there is an important nuance here. Although it looks like we shifted coordinate in the [Date\_] dimension, actually we did it inside [Ship Date] and [Delivery Date] dimensions, and coordinate inside [Date\_] remained the same. Since shipment of the order can happen with delay after order was created, we will get skewed results. In the extreme, if there is always at least one day passed before order is shipped - running the above expression at the day level will always result in NULL. Therefore for the above formula to work we need to shift [Date\_] dimension to the neutral state - meaning at its Root.

The following expression demonstrates the fix:

```
Aggregate(
 (
   NULL:LinkMember(ClosingPeriod([Date_].[Calendar].[Date_]),[Ship Date].[Calendar]),
   LinkMember(OpeningPeriod([Date_].[Calendar].[Date_]),[Delivery Date].[Calendar]):NULL,
   Root([Date_])
 ), Measures.[Internet Transaction Count]
)
```

We can test this expression with the following query

```
WITH
MEMBER Measures.ActiveOrders AS
Aggregate(
 (
   NULL:LinkMember(ClosingPeriod([Date_].[Calendar].[Date_]),[Ship Date].[Calendar]),
   LinkMember(OpeningPeriod([Date_].[Calendar].[Date_]),[Delivery Date].[Calendar]):NULL,
   Root([Date_])
 ), Measures.[Internet Transaction Count]
)
SELECT {Measures.[Internet Transaction Count],Measures.ActiveOrders} ON 0
, Descendants([Date_].[Calendar], [Date_].[Calendar].[Date_], BEFORE) ON 1
FROM [Adventure Works]
```

---

## Notes about Notes from Microsoft BI Conference

_Published 2007-06-02 00:16 · Tags: performance, mdx, ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/06/02/notes-about-notes-from-microsoft-bi-conference.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/06/02/notes-about-notes-from-microsoft-bi-conference.aspx))_

I was reading the blog post "[My notes from Microsoft BI Conference](http://www.ssas-info.com/VidasMatelisBlog/?p=20)" by Vidas Matelis. It is a collection of notes recorded at different presentations, chalk talks etc. I felt that I agree with some of them, disagree with some, and have no opinion about some. I felt like it would be useful to write down my thoughts about these notes. Of course, when I don't agree with them - it doesn't mean that I am right - I am merely expressing my opinion on a matter, which is subjective. I also apologize upfront if any of my comments sound critical - my intent is not to critique, but to open a discussion, as an old saying goes "The truth is born in dispute". I will be citing the selected notes from Vidas's blog and then add my commentary.

- Attribute relationship is important. I have heard that at least 10 times in different sessions.

Indeed. If I were asked what is the single most important advice I could give to the cube designers - it would be to define correct attribute relationships in the dimensions. Note the accent on the word 'correct'. Lately, way too often I stumble upon cubes where people have heard how important attribute relationships are, so that they marked attributes related even if there was no true 1-to-many relationship between them. This could lead to disastrous results. If attributes are not 100% 1-to-many, the numbers in the cube could and will be wrong. They could even be non-deterministic ! Remember, it is very important to define relationships and convert hierarchies to be natural, but only if these relationships truly exist in the data.

- For MOLAP partitions no need to specify slice property, it is detected automatically.

I don't agree with this statement. It is only true for the single member slices. I.e. if we have daily partitions, it is not necessary to tell Analysis Services what day the MOLAP partition was processed for, because it will detect it automatically. But if the slice consists of more than one member - Analysis Services might not pick it up with great precision. What AS will do is to detect a range of Data IDs per attribute. Since the user has no control over how Data IDs are assigned to members, if partition has slice of only two members, it may turn out that their Data IDs are first and the last in the attribute, and the range will cover the entire space.

- If your partition is at the day or week level, no aggregations are possible for month level. Aggregations cannot cross partitions.

It is true that aggregations cannot cross partitions. But, of course, it is not true that aggregations are not possible at higher levels. What this note probably meant to say was that it isn't worth to set aggregations at the level above the one where partition is sliced by a single member.

- Each KPI formula is defined as hidden calculated measures, except when it is just reference to another measure. For better performance consider creating real calculated measures with properly designed calculations and then use these measures in KPI definitions.

Yes, KPIs may create hidden calculated measures, and not just for the KPI value, but for other properties as well - i.e. Goal, Trend etc. I have written about it here - [www.sqljunkies.com/WebLog/mosha/archive/2005/12/31/cube_init.aspx](#default-members-mdx-scripts-security-kpis-and-perspectives). What is not clear from this note is how creating real calculated measures is going to help performance. The truth is - it won't help by itself. What this note probably meant was that if the calculated measures are created manually in the MDX Script, the cube designer has more control. For example, it is possible to specify performance related properties such as NON_EMPTY_BEHAVIOR, or non-performance properties such as FORMAT_STRING. It is possible to use this calculated measure inside SCOPE statement etc. So it gives flexibility both in functionality and in making performance optimizations.

- In multiple sessions I have heard talking about ”VisualTotals” problem. Basically best performance can be achieved for natural hierarchy totals - when children’s parent contains total value. When you use any filters, roles security based on username, subselect statements, etc, visual totals are calculated and performance will be affected.

There is some confusion going on inside this note. For example, what "roles security based on username" has to do with Visual Totals ? What's true is that Visual Totals have different forms - query based with subselects and "Default Visual Mode" connection string property, session based with named sets using VisualTotals function and CREATE SUBCUBE statement, there are Visual Totals which can be defined in the dimension security. But they are not inherently performance destroying. Different forms of Visual Totals have different semantics and different effect on performance and on caching. Putting blank statement that they are bad for performance just isn't right.

- In pre SP2 release you were able to increase YTD calculation performance by using fancy logic (Mosha blog example). After SP2 best performance can be achieved by using simple YTD() function.

I want to clarify this. The comment about "Mosha blog example" probably refers to the following blog post: [www.sqljunkies.com/WebLog/mosha/archive/2006/11/17/rsum_performance.aspx](#performance-of-running-sum-calculations-in-sp2). But this is exactly where I describe what a great performance SP2 delivers by using simple YTD() function ! I never fancied computing running sum using fancy logic. I got confused with either Richard Tkachuk or Chris Webb, both of whom blogged about fancy ways to compute running sum. I intentionally don't link to their posts, because I believe that the simpler the MDX expression is - the better.

- Excel 2007 uses subselects and that means visual totals. But you can run run excel in backward compatibility mode

More confusion about Visual Totals. Yes Excel 2007 uses subselects. Yes it means Visual Totals. But even when you run Excel in backward compatibility mode - you still going to get Visual Totals !!! Not through subselects, but through session property "Default Visual Mode". What this note probably meant to say, that when you run Excel in backward compatibility mode, you don't get subselects.

- 64bit machines does not run faster than 32bit. Many older 64 bit machines actually run slower than 32bit. That was fixed recently. 64 bit machines just lets you use more memory.

This is controversial statement. I am sure that in the scenarios that the presenter talked about this is true. However, there are also pieces of the engine code, which are explicitly optimized for 64bit, and where the performance of 64bit is better than 32bit, so it isn't just memory. But YMMV...

- In real life don’t just do full process on cube. Plan how you can improve processing. It is recommended that you submit in separate transactions ProcessData and ProcessIndexes statements instead of ProcessFull.

I wish there were more explanation behind this statement. Real life is complicated. Perhaps sometimes separating ProcessData and ProcessIndexes is the right thing, especially when the goal is to reduce processing window. But running queries on top of the data which doesn't have indexes could be disastrous for performance. So do the right thing for your setup. Don't just plan how you improve processing, plan how you improve overall system performance, and do what is more important in your scenario (for some people it is processing, for some it is queries, for some it is mix).

- Process partition clears cache for all partitions in affected measure group.

This statement makes it look like there are separate caches per partition. In reality data caches are per measure group (for SE) and per cube (for FE).

- If you are using crossjoin, put larger set always as first parameter of crossjoin

I was really puzzled by this one. There must be a justification for it, but I cannot think of it. However, I do agree that order of sets in crossjoin does matter a lot for performance, but it isn't the sizes of sets which are important in my opinion. It is complexity of MDX expressions behind them. The reason is very simple - CrossJoin function usually uses nested loop join algorithm. Therefore the sets with more complex MDX expressions should be the outer sets, and the simpler ones should be inner sets. This can be illustrated on the example from Adventure Works. The first query, where complex Filter is the outer parameter of CrossJoin returns instantaneously

```
WITH MEMBER Measures.Test AS
Count(
 Crossjoin(
  Filter([Customer].[Customer Geography].[Customer], LEFT([Customer].[Customer Geography].CurrentMember.Name,3) = "Mar")
  ,[Promotion].[Promotions].[Promotion]
 )
)
SELECT Test ON 0
FROM [Adventure Works]
```

While changing the order of sets in CrossJoin and putting complex Filter as inner parameter like in the following query, executes for long 6 seconds:

```
WITH MEMBER Measures.Test AS
Count(
 Crossjoin(
  [Promotion].[Promotions].[Promotion]
  ,Filter([Customer].[Customer Geography].[Customer], LEFT([Customer].[Customer Geography].CurrentMember.Name,3) = "Mar")
 )
)
SELECT Test ON 0
FROM [Adventure Works]
```

- Exist function works on dimensions, not cubes, so they are faster

First, Exist**s** function can work on either dimensions or measure groups. Second, the argument about "faster" is not clear to me. What is faster than what ?

- Fastest filter example: Exists(Customer.Members, Gender.[Male])

Here is even faster expression: Descendants( Gender_Customer_Hierarchy.Gender.[Male], Gender_Customer_Hierarchy.Customer, SELF ). I.e. if you have user natural hierarchy from Gender to Customer (it is natural because customer can have only one gender!), then using Descendants will always be better than Exists. Exists, however, is more universal, since it is usually used on top of attribute hierarchies and doesn't depend on the user hierarchies. But morale here is if you did define user hierarchies - don't be afraid to use them, since they will give boost in performance.

- If you have defined MeasureExpression, no aggregations are used.

That is no aggregation are used to derive the results at higher granularities, but aggregations can be used if the granularity is the same. Measure expressions in this respect behave just like Distinct Count and Many to Many dimensions.

- Kernel profiler could be used to show CPU usage per each Stored Procedure. This might help you find slowly performing Stored Procedures.

Another best practice is to integrate stored procedures with Trace through Context.TraceEvent method. This will give a lot of insight into performance of stored procedure. More details are in my "[Best practices for server ADOMD.NET stored procedures](#best-practices-for-server-adomdnet-stored-procedures)" blog.

- Best performance can be achieved using standard aggregation functions instead of rewriting them (Example LastChild). But some of them require Enterprise Edition of SQL Server.

LastChild is not such a good example here, because performance differences between semiadditive measure LastChild and carefully written MDX are not that big. Better example is LastNonEmptyChild, where no matter how it is reimplemented in MDX, the built-in semiadditive measure will always be significantly better. But there is also a counterexample. It is possible to implement AverageOfChildren functionality in such a way that it will perform better than built-in semiadditive function. More details are in this blog post: [www.sqljunkies.com/WebLog/mosha/archive/2007/05/27/counting_days_mdx.aspx](#counting-days-in-mdx). (it is not pure MDX solution since it requires creation of auxiliary measure group, but still).

---

## Katmai June CTP - Attribute Relationships tab

_Published 2007-06-07 20:41 · Tags: katmai_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/06/07/katmai-june-ctp-attribute-relationships-tab.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/06/07/katmai-june-ctp-attribute-relationships-tab.aspx))_

As everybody knows by now, the first widely public CTP of Katmai has been [released on Microsoft connect site](https://connect.microsoft.com/SQLServer/content/content.aspx?ContentID=5395). It is accompanied by documentation about what are the new features expected in SQL 2008. But this documentation is a little bit too high level, and also it doesn't tell which piece of the planned functionality is included in the June CTP and which one isn't. I am going to cover one feature for the Analysis Services. Since none of the interesting OLAP engine features and performance improvements are included in this release, I will talk about UI part - specifically about new tab in the dimension editor called "Attribute Relationships". It has been explained many times and on many occasions that attribute relationships are very important both for the performance of the system and for the correctness of the results. Yet, in the Business Intelligence Development Studio (aka BIDS) the UI for defining attribute relationships was not optimal (drag and drop in the tree view), and the visual representation of the relationship lattice was missing. The [BIDSHelper](http://www.codeplex.com/bidshelper) project by Greg Galloway and Darren Gosbell somewhat filled the gap for the visualization in SSAS 2005 with the [Visualize Attribute Lattice](http://www.codeplex.com/bidshelper/Wiki/View.aspx?title=Visualize%20Attribute%20Lattice) addin. In Katmai, SSAS team rightfully decided to give the subject full attention by dedicating special tab in the dimension editor. I decided to test how well this UI can handle less trivial scenarios. As a test case I have chosen simplified version of the Time dimension. The structure that I wanted was the one outlined in my blog about calculations in the Time dimension - on the picture on the below.

[Image: image](http://www.mosha.com/msolap/images/DateLattice.gif)

First, I have built this dimension in SSAS2005, and used BIDSHelper addin to visualize it. The result is shown below:

[Image: image](http://www.mosha.com/msolap/images/bidshelper_date.jpg)

It looks similar to the picture above. The edges between vertices do not have arrows, but the convention is that arrow always points upwards. The biggest problem he is that edges of the graph cross themselves. While it is not always possible, the graph for this dimension is a planar graph. If only the vertex for Year attribute could have moved to the far right side. The code in BIDSHelper doesn't even attempt to do it though, so we are somewhat lucky that there is only one vertex at the wrong place, more lines could've crossed themselves. But otherwise, the picture is pretty clear. Now, let's move the same project to SSAS2008 and open the same dimension in the Attribute Relationship tab.

[Image: image](http://www.mosha.com/msolap/images/ar_katmaictp_date.png)

We notice few things here. First, the edges still cross themselves, even after pressing 'Auto-Arrange' button. But it is better then with BIDSHelper, because here we only need to swap Year and Quarter of Year attributes. Since this is read/write environment, the boxes representing attributes can be moved around the screen. It was not obvious to me how to do it, because clicking inside the box invoked drag-and-drop functionality. But clicking precisely on the border of the boxes change mouse cursor and switches to the move mode. Next thing to notice is the fact that there is something strange about Day of Month attribute. While all other attributes got their own boxes, this one didn't. It shows inside the box of Day of Quarter attribute. I talked to the lead PM and dev lead for this feature, and they explained the rules of when attribute gets its box and when it doesn't. I thought that the rules were unnecessary complex and definitely not intuitive, since Year and Day of Month are really symmetric with respect to attribute relationships, yet Year got its box and Day of Month didn't. Next thing to notice is that some edges are blue and have a warning sign on them. The warning warns about diamond shape relationships which don't have hierarchies going across such relationships. It is a limitation of SSAS2005, which hopefully will be eliminated in SSAS2008, but so far it is still there. It is really almost a bug, that attribute decoding won't work correctly for the attributes which have more than one incoming relationship unless there are hierarchies across these relationships. It is possible to turn off this warning by going to Project pane, right click on database -> Edit Database -> Warnings -> Dimension Design -> uncheck "Avoid diamond-shape relationships not covered by hierarchies". Not sure why turning off warnings is under Edit database, but there it is. And last thing that I noticed was that the key attribute, which is always a tree of the graph, is positioned at the left upper corner, and the graph grows to right and down. I thought that the BIDSHelper's layout, which is from bottom up, and with root in the middle looked better, but this is probably matter of taste. Anyway, had the root been positioned in the middle of the screen, the graph would've looked more symmetric. After manually moving the shapes, here is how the result looks. If it could do this by default, I would be happy :)

[Image: image](http://www.mosha.com/msolap/images/ar_manual_katmaictp_date.png)

---

## MDX is like chess. Are you ready to play against Grandmaster ?

_Published 2007-06-09 00:01_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/06/09/mdx-is-like-chess-are-you-ready-to-play-against-grandmaster.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/06/09/mdx-is-like-chess-are-you-ready-to-play-against-grandmaster.aspx))_

_Warning: This post carries no or very little practical value. It is mostly obscure. However, if you are MDX junkie, you may find it interesting._

I read [this post](http://www.panorama.com/blog/?p=55) by Panorama employee Oz Shal-Bar. It is very well written - it talks about non-trivial issues with MDX interop between different providers, yet it is very entertaining. It isn't written in a dull boring technical staff, but in a captive style typical to detective stories. I wish I could write like that ! And while I don't sympathize with the subject of the post, i.e. I think it solves the artificial problems, I really enjoyed reading it. It poses a riddle, and I love riddles, even when I think they are completely made up and don't reflect real problems. Oz's solution is witty and elegant given all the constraints he had to work through. However, as I was reading this post, I felt that there are few places that I would've liked to comment on. I tried to leave a comment about some of them, but as of today, my comment didn't make it through moderation system. And I was thinking more about this riddle, and I thought I had something meaningful to add to it and that there is a certain class of readers of my blog who would like it too. Hence this post - my reply to Oz. While it may appear as a critique (or even arrogant) to some, I felt like the entertaining tone of the original post invited response in the same tone. Besides, I myself is a former Panorama employee, and I still know couple of people there (Kobi and Danny), so I trust that I won't be misunderstood. So here we go. If you are in for a ride, please start with reading the [original post](http://www.panorama.com/blog/?p=55), otherwise you won't get much from mine.

"_MDX is like chess - knowing the rules doesn't mean you know how to play_". What a wonderful opening line. Well, indeed, I agree with it. But what if you were to play the Grandmaster ? He won't miss subtle inaccuracies which you can let in a casual game. And in a position that you consider to be won, he will find the stunning move that will turn the tables... So let's analyze the riddle from the end. The article ends with the following MDX expression:

```
{
Generate (Filter ( { [Measures].CurrentMember }, Condition), [True Set])
,
Generate (Filter ( { [Measures].CurrentMember }, NOT Condition), [False Set])
}
```

And Oz proclaims "Check Mate!!!". But is it really ? Does the above expression always really solves the original problem ? The answer is - no, it doesn't ! This isn't a Check Mate yet, although it is pretty close to one. Can you see what's wrong with this expression ? When wouldn't it work as desired ? I guess the rules of the game were not fully described... There are subtleties to how Generate function works, which make this solution a wrong one. Let's read carefully definition of the Generate function in MDX. We will use the very first version of OLEDB for OLAP spec which came out on [September 9, 1997](http://www.microsoft.com/presspass/press/1997/sept97/msolappr.mspx) (and you can see Panorama in the list of companies who announced support for that spec!). This very first version already contains enough description about Generate function to spot the problem. Let's read the relevant portion of the "[Set Value Expression](http://msdn2.microsoft.com/en-us/library/ms711544.aspx)" section of the spec:

> _If the optional ALL flag is specified, all duplicates are retained in the result. If ALL is not specified, duplicates are removed._

What this tells us is that when the optional ALL flag is not specified, Generate will eliminate duplicates from the set. Therefore if either [True Set] or [False Set] had duplicates in them, the result of the above expression will be wrong, since it will return Distinct([True Set]) or Distinct([False Set]). To fix it we should really write

```
{
Generate (Filter ( { [Measures].CurrentMember }, Condition), [True Set], ALL)
,
Generate (Filter ( { [Measures].CurrentMember }, NOT Condition), [False Set], ALL)
}
```

For now let's assume that this is the final answer, but we will revisit it later. Now, let's go back to the beginning and walk through it. Let's talk a little about the very first, most intuitive and most performant solution Iif (Condition, [True Set], [False Set]). Oz dismisses this solution with the following comment: "_it’s just that Instant-If shouldn’t return sets, only numbers, strings, or members._" Apart from the fact that Iif stands for "Immediate IF", not for "Instant IF" what else is wrong with this statement ? It is true that according to the official spec, IIF is not supposed to return sets. In the "[Conditional Expressions](http://msdn2.microsoft.com/en-us/library/ms715036.aspx)" section it clearly states that "_The data type of \<true_part> must be the same as the data type of \<false_part>. That is, either both are numeric value expressions or both are string value expressions._". But why did Oz added "_or members_" piece ? It is clearly not part of the spec. You may say - yes, but he didn't refer to the formal spec when he said "_shouldn't_", but rather to AS2000 (and OLAP Services 7.0) implementation which seem to allow members in the \<true_part> or \<false_part>. Are you sure it allows members ? Yes, you just tried and it worked ! Excuse me, but then let's also try some other data type, like tuple. Hey - that worked too. What about hierarchy object ? Works great as well ! So should the statement say "_only numbers, strings, members, tuples or hierarchies_" then ? No, it shouldn't. The right answer is "_only numbers or strings_". The reason you can use hierarchy object is because there is an implicit conversion in MDX from hierarchy to member object by applying .CurrentMember function. That's the reason why you can say \<hierarchy>.PrevMember - because behind the scenes it is translated to \<hierarchy>.CurrentMember.PrevMember. And the reason you can use member object is because there is an implicit conversion in MDX from member to tuple, by simply constructing tuple with single hierarchality in it: \<tuple> = ( \<member> ). And the reason why you can use tuple object is because there an implicit conversion in MDX from tuple to the scalar data type (such as number or string) by applying the .Value function. I.e. \<tuple>.Value. This, by the way, makes .Value the most heavily used MDX function, with people not even realizing, that when they write expression Sales - Cost, it actually get translated to something like (Sales).Value - (Cost).Value.

AS2005 greatly relaxed the limitation of IIF, as documented in the [BOL for IIF function](http://msdn2.microsoft.com/en-us/library/ms145994(SQL.90).aspx): "_In Microsoft SQL Server 2000, Analysis Services supported only numeric and string return types, and the types of specified expressions had to be the same. These restrictions do not apply to SQL Server 2005 Analysis Services (SSAS)._" I can only add, that scalar data types are not limited by numbers or strings. AS2005 supports wide variety of other data types, such as booleans, dates, times, currencies etc. Hey, AS2000 supported currency as well.

Let's move on, to the StrToSet solution - StrToSet ( Iif (Condition, “[True Set]”, “[False Set]”)). This is good solution for AS2000. But what's up with Oz's comment that "_Besides, what if the sets are huge? Conversion might be time & memory consuming._". What we are converting here are names of the sets, i.e. very small strings "[True Set]" is only 10 characters and "[False Set]" is only 11 characters. It doesn't matter whether the set itself will be huge or not. There will be no additional memory allocated - we referred to set by name, of course AS is not going to duplicate it ! There is nothing time or memory consuming in this solution. StrToSet function has other problems, of course, mostly related to how it interferes with cache management, but these are really orthogonal and we cannot explore them in this article.

What about the next solution, the one involving Filter - Filter ([True Set], Condition). The only comment Oz makes here is that "_Alas, it’s very time consuming! Applying the condition on \*all\* members?_". I agree on the performance comment, but why there is no mention that this is simply wrong thing to do ! The Condition gets evaluated in the context of the tuples inside the [True Set], which is the different context from being outside. So it is possible, that while outside Condition will evaluate to True, inside the Filter, it may evaluate to False. Or even worse - it will be True for some tuples in [True Set], and False for others ! This is definitely not going to work...

Now we are coming back to the final solution. It seems to be OK after the addition of the ALL flag. And it is in fact a working solution in both AS2000 and AS2005 (although not the best one). But will it work with SAP BW. I know very little about SAP BW support of MDX. Definitely much less than Oz. But I did read his other blog "[MDX as a cross-platform query language](http://www.panorama.com/blog/?p=44)". And I learned there about SAP BW interpretation of some of the core concepts in MDX, such as current context. Basically, SAP BW completely ignores the current context inside Filter function. (I actually wonder whether the query language that SAP BW implemented can be called MDX at all - while the syntax does look like MDX, deviating from one of the most fundamental principles makes it something else in my opinion. But I won't go there). Anyway, apparently, in SAP BW version of MDX, while you are inside Filter function, you have to explicitly mention all the dimensions for which you want to use context. But doesn't it mean that Condition evaluated inside Filter({Measures.CurrentMember}, Condition) and just Condition might return different results ? The truth is - I don't know, because as I said, I know very little about SAP BW interpretation of MDX. But we already introduced so many artificial restrictions, so it won't hurt to put one more. Let's assume that we cannot use Filter function. What now, is there solution for the riddle ? Well, of course, there is, and actually there is more than one alternative solution !

So, do you see any other approach ? Here is a hint - with Filter falling out of favorites, how about going back to the IIF function. We know that by the rules we cannot return sets from it, but we still can return strings and numbers. Strings were the dead end, because by the rules we cannot use StrToSet, so this leaves us with numbers. We can check condition inside IIF, and return different numbers from it. See where we are heading ? Or need a little more help ? Here is another hint: MDX has plenty of functions which operate on sets. We can do unions, intersects, crossjoins, extracts, subtractions, subsets etc. Wait a second - did I say "subset" ? Of course ! We can take a subset of the original set. If the condition is true - we will take the whole set, and if it is false, then empty subset. I.e. either one of Head, Tail or SubSet functions will work here. Head(\<set>, \<count>) is the simplest to work with. If we call Head(\<set>, 0) we will get empty set, but Head(\<set>, \<set>.Count) will return the entire set. So the solution will look like following:

```
{ Head([True Set], IIF(Condition, [True Set].Count, 0)), Head([False Set], IIF(Condition, 0, [False Set].Count)) }
```

Nice work ! So could I say "Check Mate" now ? What do you think ? Not quite... There is more to this problem. But like in any good chess article, I should leave some exercise to the reader. Not to be too hard on you, I will leave only two questions for you to solve. One is moderate, and one is difficult. I will give you some time - you can either email me with solution or leave it in the comments claiming the hall of fame (if your solution is correct, of course!). When the "some time" will pass, I will announce the winner and post the answers. Not sure how soon this will happen, as I am about to leave for a family vacation, and I don't know how easy it is to find Internet Cafe in coastal Italy :) But you get at least a week to think about it. Here are the questions:

1\. Find yet another solution to the riddle which doesn't require neither IIF nor Filter functions.

2\. There is a flaw in the solution with the Head function which isn't there in the solution with Generate over Filter. Can you identify this flaw ?

3\. In both solutions (with Head and with Generate over Filter) the Condition is evaluated twice. Is there a solution under given constraints which requires only single evaluation of solution ?

Good luck !

---

## BI Survey 7

_Published 2007-07-16 22:53_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/07/16/bi-survey-6.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/07/16/bi-survey-6.aspx))_

Nigel Pendse has been running "The OLAP Survey" for the last 6 years. It has quickly became the most important and insightful survey of major OLAP tools. Microsoft has purchased every copy of the survey and deeply studied it. We sure learned a lot. The data points collected in the survey made it into the internal specs, presentations and whitepapers. This year the survey is running again, but this time it changed the name to "BI Survey". Despite name change, the essence is the same. I encourage everybody to participate. Tell us how you use the product. Tell us what you like about it. And most importantly, tell us what you don't like - what is wrong with the product. There will be lots of people in the product team looking into this data.

The text of standard invitation follows:

_We would very much welcome your participation in The BI Survey. This is the largest independent survey of business intelligence/OLAP users worldwide. The Survey will obtain input from a large number of users to better understand their buying decisions, the implementation cycle and the business success achieved. Both business and technical respondents are welcome._

_The BI Survey is strictly independent. While Microsoft and other vendors assist by inviting users to participate in the Survey, the vendors do not sponsor the survey, nor influence the questionnaire design or survey results. As a participant, you will not only have the opportunity to ensure your experiences are included in the analyses, but you will also receive a summary of the results from the full survey. You will also have a chance of winning one of ten $50 Amazon vouchers. Click here to complete the survey on-line:_

_English version: [www.eu-survey.com/BI/4](http://www.eu-survey.com/BI/4)_

_German version: [www.eu-survey.com/BI/72](http://www.eu-survey.com/BI/72)_

---

## MDX is like chess - Solution to the puzzle

_Published 2007-08-14 18:22 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/08/14/mdx-is-like-chess-solution-to-the-puzzle.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/08/14/mdx-is-like-chess-solution-to-the-puzzle.aspx))_

It is time to publish the solution to the MDX puzzle from the "[MDX is like chess](#mdx-is-like-chess-are-you-ready-to-play-against-grandmaster-)" blog. I wrote it before going to my summer vacation. Since then I received several answers. While nobody answered correctly all 3 questions, there are still winners. In a spooky coincidence, the 3 winners are from 3 countries that I visited during my vacation, and I was actually been able to meet with 2 of them ! And the winners are

1\. **Oz Shal-Bar**. Oz is the Panorama employee whose blog entry triggered my blog replay and the puzzle. Oz solved correctly first and third questions. When I visited Panorama office in Israel, I met with Oz and gave him the first price - the chess set with my autograph.

2\. **Francesco De Chirico**. Francesco solved first question only, but he gave the most complete answer for it. Unfortunately, I found about his answer only upon my return from Italy, so I couldn't arrange a meeting.

3\. **Marius Dumitru**. Marius is the only person who was able to solve the second question.

And now for the solutions themselves. You should reread the original [blog](#mdx-is-like-chess-are-you-ready-to-play-against-grandmaster-) for the problem setting.

1\. Find yet another solution to the riddle which doesn't require neither IIF nor Filter functions.

This turned out to be the simplest question with variety of different answers. Popular answer was to use CASE operator instead, and while technically this is correct, I felt that this solution was a little bit of cheating and going against the spirit of the riddle. But several people also found the more elegant solution. This solution relies on the implicit conversion from boolean data type to integer data type. The idea is to modify the code at the end of the post and replace IIF over Condition for computing length of Head, to simply multiply the length of the set by either 0 or 1. Here is Francesco's code:

```
{ Head([TRUE SET], ([TRUE SET].Count * ABS(Condition))), Head([FALSE SET], ([FALSE SET].Count * ABS(NOT(Condition])))) }
```

The reason why Francesco used ABS function is because in AS2005 true maps to -1 and false maps to 0, but in AS2000 true maps to 1 and false still to 0, so use of ABS is the only way to keep solution working in both versions.

2\. There is a flaw in the solution with the Head function which isn't there in the solution with Generate over Filter. Can you identify this flaw ?

This turned out to be the most tricky question. There were multiple attempts to solve it, but only Marius gave correct answer. The problem with Union of Heads happens when True Set and False Set have different dimensionalities. Even though one of the Heads will end up empty set, the MDX keeps track of dimensionality of empty sets too. And then Union will detect two sets with different dimensionalities and will raise an error.

3\. In both solutions (with Head and with Generate over Filter) the Condition is evaluated twice. Is there a solution under given constraints which requires only single evaluation of solution ?

In my opinion, this was the most difficult question, and Oz solved it absolutely correctly. I copy below his answer verbatim - there is nothing I could add to it !

> Let's call [Larger True] this condition: '[True Set].Count > [False Set].Count'  
> Now, the solution would be:
>
> ```
> SubSet(
> {
>   Head([True Set], Iif([Larger True], [True Set].Count, 0)),
>   [False Set],
>   Head([True Set], Iif([Larger True], 0, [True Set].Count))
> },
> Iif(Condition, Iif([Larger True], 0, [False Set].Count), Iif([Larger True], [True Set].Count, 0)),
> Iif([Larger True], [True Set].Count, [False Set].Count)
> )
> ```
>
> First, I make a union of the true/false sets, but make sure the larger set is first. Then I use subset, from the beginning of the first set, or the beginning on the second set, depending on the condition (the only place I use the condition), and depending on which set was first. The count of the subset is the count of the larger set – that's why I had to have the larger set first

---

## PASS Presentation "Deep Dive into MDX"

_Published 2007-08-14 19:07_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/08/14/pass-presentation-deep-dive-into-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/08/14/pass-presentation-deep-dive-into-mdx.aspx))_

[SQL PASS](http://www.sqlpass.org) organization holds the [Summit 2007](https://www.sqlpass.org/summit/Pages/default.aspx) this year in Denver, CO from Sep 17 to Sep 21. I always liked attending PASS summits, but this year I have been honored by the PASS committee who offered me to present at [pre-conference seminar](https://www.sqlpass.org/summit/Pages/Pre-Conference.aspx) on the subject of my choosing. Pre-conference seminars don't have the glory of the conference presentation, because they are, well, pre-conference, so the attendance is light, as most people arrive only to the conference itself. However, the pre-conference seminar runs for whole 7 hours, as opposed to 1 or 1.5 hours of the normal PASS presentation. I always wanted to do a deep presentation on the MDX internals, but it is difficult to do in 1.5 hours only and in the full room with people. But it is so different in a setting where there are only few dedicated people, who are really into MDX (otherwise why would one choose to pay money to suffer through 7 hours of MDX talk!). I must admit that I am somewhat nervous about it, because I never presented 7 hours straight before, and it is a lot of work to make such a presentation. If you are one of the people registered for the PASS and you are interested in attending my session, I would really like to know what would you like to hear - there is still plenty of time to make changes to the presentation. And even if you won't attend the session, I would still like to hear the suggestions. You can either leave your suggestions in the blog comments or email them to me. Thanks in advance !

Here is the official blurb

> This class is for seasoned MDX practitioners who have mastered “Fast Track to MDX” and who feel very comfortable with “MDX Solutions Second Edition”. We will talk about MDX semantics such as calculation precedence, multiselects, coordinate overwrites, visual totals flavors, arbitrary shaped subcubes and how all that can be leveraged to get MDX calculations to return desired results. We will also discuss important internals such as caching subsystems, query optimizer, execution plans and more. This isn’t a pure theoretical knowledge, we will see how it can be directly applied to optimize performance of MDX calculations. Differences between AS2005 and Katmai (AS2008) will be discussed where appropriate.

---

## AS Query Performance Hands-On-Lab during PASS

_Published 2007-08-15 22:58_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/08/15/as-query-performance-hands-on-lab-during-pass.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/08/15/as-query-performance-hands-on-lab-during-pass.aspx))_

More information about upcoming [SQL PASS summit](https://www.sqlpass.org/summit/Pages/default.aspx). We just got confirmation that we will have 3 spots for the "SQL Server Analysis Services Query Performance Comparison Lab". Richard Tkachuk (of [www.sqlserveranalysisservices.com](http://www.sqlserveranalysisservices.com) fame) is hosting these labs, and I will join him during Wednesday session. The idea behind it is the following. We will have computers in the lab running the yet-not-released CTP build of Analysis Services 2008 side by side with Analysis Services 2005. People will bring their own cubes and their MDX queries and will run them side by side on both versions. More in Richard's own words below:

> Richard Tkachuk, a Program Manager on the Analysis Services team, is hosting a lab to compare Analysis Services calculation performance on SQL Server 2005 vs SQL Server 2008. Calculation performance is one of the themes of Analysis Services in SQL Server 2008 and Richard will have an early build of the release in the lab. This is a great opportunity for you to bring your own cubes, queries and MDX questions into the lab and see how things compare. Join him in room \__\_ in one of the three scheduled sessions on Wednesday or Thursday. Prizes will be awarded for best performance improvement (and worst if we find any!), most complex calculation scenario and other categories.

---

## MDX in Katmai: Dynamic named sets

_Published 2007-08-25 10:16 · Tags: mdx, katmai_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/08/25/mdx-in-katmai-dynamic-named-sets.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/08/25/mdx-in-katmai-dynamic-named-sets.aspx))_

The September CTP of Katmai (speculated to be released during PASS) is expected to be the first Katmai CTP to contain significant improvements in the OLAP engine. The most important one (which is, in my opinion, is also the most important AS Katmai feature) is changes to the query optimizer, which are nicknamed "Block computation mode" in the whitepapers and webcasts. I can't wait for it to be released to start blogging about new execution plans. But while we all wait for this CTP, perhaps it is a good time to cover other changes which were already released in the previous CTPs. June CTP featured four relatively small additions to MDX, and I will cover today the most interesting one - dynamic named sets. (The other three are - CREATE KPI statement, ability to specify additional properties such as display folder, associated measure group etc inside CREATE MEMBER statement, and ability to update calculated member "on the fly").

#### **Semantic of dynamic named sets**

Named sets have been part of MDX from the very first version. Named sets can be defined for the query (using the WITH SET clause), for the session (using CREATE SESSION SET in the session) or globally for the entire cube (using CREATE SET statement inside MDX Script of the cube). Named sets were always static, in a sense that they were calculated only once, in the context where they were defined. It wasn't a problem for query named sets, since their lifetime was lifetime of the query anyway, and it also usually wasn't a problem for session sets, since they were typically created by the client application, for example OWC creates session named sets to be used as axes in the future queries. However, the named sets defined in the cubes had a problem. The main reason to define named sets in the cube was to expose them to the end users. Most modern client tools such as Excel 2007 have UI to let the user use the cube named sets in the query. However, since these sets are computed only once, when the MDX Script is evaluated, their applicability was severely limited. Let's take an example to illustrate why. Suppose we want to find all the products which have negative gross profit margin. Normally, in MDX we could write the following statement:

```
SELECT
 [Measures].[Gross Profit Margin] ON 0
 , NON EMPTY [Product].[Subcategory].[Subcategory] HAVING [Measures].[Gross Profit Margin] < 0 ON 1
FROM [Adventure Works]
```

This brings back 3 products - Caps, Jerseys and Touring Frames. Now let's slice by year 2004 and see how profit margins look there:

```
SELECT
 [Measures].[Gross Profit Margin] ON 0
 , NON EMPTY [Product].[Subcategory].[Subcategory] HAVING [Measures].[Gross Profit Margin] < 0
ON 1
FROM [Adventure Works]
WHERE [Date].[Calendar Year].&[2004]
```

The new result is only Jerseys and Road Frames. Apparently, Caps and Touring Frames made recovery in 2004.

However, the end users are not expected to master writing MDX queries, even the simple ones above. The end users want to work in UI environment such as Excel. Therefore the cube designer can put the named set defining products with negative profit margin inside the MDX Script of the cube:

```
CREATE SET [Adventure Works].NegativeMarginProducts AS
  Filter([Product].[Subcategory].[Subcategory], [Measures].[Gross Profit Margin] < 0)
```

Now, this set will appear in Excel 2007 under the Product dimension, and can be dropped into rows with single mouse click. Excel will generate the query like the following:

```
SELECT [Measures].[Gross Profit Margin] ON 0
, NON EMPTY NegativeMarginProducts ON 1
FROM [Adventure Works]
```

This will work fine, the results are good. However, when the user slices by year 2004, the following query is generated

```
SELECT [Measures].[Gross Profit Margin] ON 0
, NON EMPTY NegativeMarginProducts ON 1
FROM [Adventure Works]
WHERE [Date].[Calendar Year].&[2004]
```

And the result is no longer good. It still shows Caps, Jerseys and Touring Frames, even though Caps and Touring Frames have positive margins in 2004. The reason is simple - the named set NegativeMarginProducts was evaluated only once and in the context of [Date].[All Periods] - therefore the content of this named set remains the same regardless of how the current query is sliced.

And this is exactly the problem that Katmai's dynamic sets are designed to solve. Dynamic sets are not calculated once. They are calculated before each query, and, very important, in the context of that's query WHERE clause and subselects. In other words, using the MDX notation, we can say that using the following statement in the MDX Script

```
CREATE DYNAMIC SET <cube>.DynSet AS <expr>
```

and issuing queries

```
SELECT Function1(DynSet) FROM <cube>
SELECT Function2(DynSet) FROM <cube>
```

is functionally equivalent to issuing the following queries

```
WITH SET DynSet SELECT Functions1(DynSet) FROM <cube>
WITH SET DynSet SELECT Functions2(DynSet) FROM <cube>
```

However, dynamic sets are smarter than regular query named sets. Dynamic sets won't be evaluated at all if the query doesn't reference them directly or indirectly. Therefore, the performance of queries which don't need dynamic sets won't be compromised.

So in our scenario, we can write the following in the MDX Script.

```
CREATE DYNAMIC SET [Adventure Works].NegativeMarginProducts AS
  Filter([Product].[Subcategory].[Subcategory], [Measures].[Gross Profit Margin] < 0)
```

And all the queries will now work as expected !

#### **Using dynamic sets for performance optimizations**

While the dynamic sets were designed to address the functionality limitations of the static sets, they also can be used as very efficient performance optimization technique. Let's use as an example the problem of doing efficient ranking by value in MDX. I have covered this subject in a dedicated blog post: [http://sqljunkies.com/WebLog/mosha/archive/2006/03/14/mdx_ranking.aspx](#ranking-in-mdx). The conclusion was, that the most efficient way was to define query named set and then use RANK over it. Below is the best MDX query:

```
WITH
SET OrderedEmployees AS ORDER([Employee].[Employee].[Employee].members, [Measures].[Reseller Sales Amount], BDESC)
MEMBER [Measures].[Employee Rank] AS RANK([Employee].[Employee].CurrentMember, OrderedEmployees)
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
from [Adventure Works]
```

However, this technique does not always works. It can only be used when the user can write his own MDX query. One of the comments (from Ed) wonders exactly about this:

> _"Hi, Defining the set first definitely speeds this up. However, we are finding that doesn't work when delivering results via Excel and using filters. Because of the way Excel represents filters in MDX, the filter context is not applied to the set and thus the rank is always based on the unfiltered set. Any ideas on how to speed up RANK in this context?"_

Well, I didn't have a good answer for this question back then, but thanks to Katmai's dynamic sets, there is a good answer now. Remember, that from the functionality point of view, defining dynamic set is like having a query named set for every query. Therefore, we could simply define OrderedEmployees as dynamic set

```
CREATE DYNAMIC SET [Adventure Works].OrderedEmployees AS
  ORDER([Employee].[Employee].[Employee].members, [Measures].[Reseller Sales Amount], BDESC)
```

And we can use it inside calculated members

```
WITH
MEMBER [Measures].[Employee Rank] AS RANK([Employee].[Employee].CurrentMember, OrderedEmployees)
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
FROM [Adventure Works]
```

If there is a slice on a query now, it will be respected - note how the ranks change.

```
WITH
MEMBER [Measures].[Employee Rank] AS RANK([Employee].[Employee].CurrentMember, OrderedEmployees)
SELECT [Measures].[Employee Rank] ON 0
,[Employee].[Employee].[Employee].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Ship Date].[Calendar].[Month].&[2002]&[1]
```

#### **Using dynamic sets to detect subselects**

I am a bit reluctant to write this section, mostly because the functionality of subselects may change in later Katmai CTPs. However, it didn't change yet in the current CTPs. If it will change, this section may become obsolete. But the current functionality is that unlike WHERE clause, subselects do not change the current coordinate. Therefore calculated members which rely on the current coordinate but not at the cell value in the coordinate, fail to work correctly in the presence of subselects. This problem is well known to the ReportBuilder users, since it uses subselects. Consequently, unlike WHERE clause, subselects do not affect the result of EXISTING operator. Therefore calculations designed to work correctly with multiselect by means of using EXISTING operator, do not work when multiselect is implemented through subselects. This is a problem for Excel 2007 users. (Now I have to make myself clear, that I don't consider the solution below a clean solution to multiselect. A while ago [I said that I was looking into clean and elegant solution](#i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx) for multiselect, and I had in mind something completely different - but I still cannot really talk about it.). As an example, I will use the simple problem of counting days. Again this problem has [much better solution](#counting-days-in-mdx), but for simplicity I will use the MDX approach.

The classic approach in MDX for counting days is the following expression:

```
Count(Descendants([Ship Date].[Calendar].CurrentMember,[Ship Date].[Calendar].[Date],SELF))
```

It is simple enough, and it has few problems - it doesn't work with subselects and it doesn't work with multiselect in WHERE. The multiselect in WHERE can be solved by using

```
Count(EXISTING [Ship Date].[Calendar].[Date])
```

But subselects still won't work. The following query returns 1158 instead of 31:

```
WITH MEMBER Measures.NumberOfDays AS Count(Descendants([Ship Date].[Calendar].CurrentMember,[Ship Date].[Calendar].[Date],SELF))
SELECT NumberOfDays ON 0
FROM
(SELECT [Ship Date].[Calendar].[Month].&[2002]&[1]  ON 0
FROM
[Adventure Works])
```

The problem is that subselects are almost stealth. They cannot be detected with CurrentMember or EXISTING. However, they are not completely stealth. Subselects perform autoexist with query axes and query named sets. Remember how dynamic named sets are like adding query named set to every query. Therefore, we can define the following dynamic named set in the MDX Script:

```
CREATE DYNAMIC SET [Adventure Works].Days AS [Ship Date].[Calendar].[Date]
```

Now we are guarantee, that this set will be autoexisted with whatever subselects and WHERE we might have for the query. The following query returns correct result of 31:

```
WITH MEMBER Measures.NumberOfDays AS Count(Days)
SELECT NumberOfDays ON 0
FROM
(SELECT [Ship Date].[Calendar].[Month].&[2002]&[1] ON 0
FROM
[Adventure Works])
```

And, of course, multiselect is no longer a problem even under subselects:

```
WITH MEMBER Measures.NumberOfDays AS Count(Days)
SELECT NumberOfDays ON 0
FROM
(SELECT {[Ship Date].[Calendar].[Month].&[2002]&[1],[Ship Date].[Calendar].[Month].&[2002]&[2]} ON 0
FROM
[Adventure Works])
```

#### **Conclusion**

While they can be considered to be a small addition to MDX, dynamic named sets are very useful feature, which can be applied beyond the things it was originally designed for. It can also be used for improving performance and for solving some of the MDX semantic issues.

#### **References**

The official documentation on dynamic sets is part of CTP BOL under MDX Language Reference -> MDX Statement Reference -> MDX Data Definition Statements -> CREATE SET Statement (MDX). If you have it installed follow this path: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/eff51eeb-5e7e-4706-b861-c57b6f3f89f0.htm

For convenience, I copied the content of BOL inline below:

### Syntax

```
CREATE [SESSION] [ STATIC | DYNAMIC ] [HIDDEN] SET
   CURRENTCUBE | Cube_Name
            .Set_Name AS 'Set_Expression'
      [,Property_Name = Property_Value, ...n]
```

### Arguments

_Cube_Name_

A valid string expression that provides the name of the cube.

_Set_Name_

A valid string expression that provides the name for the named set being created.

_Set_Expression_

A valid Multidimensional Expressions (MDX) expression that returns a set.

_Property_Name_

A valid string that provides the name of a set property.

_Property_Value_

A valid scalar expression that defines the set property's value.

### Remarks

A named set is a set of dimension members (or an expression that defines a set) that you create to use again. For example, a named set makes it possible to define a set of dimension members that consists of the set of the top ten stores by sales. This set can be defined statically, or by means of a function like TopCount. This named set can then be used wherever the set of the top 10 stores is needed.

The CREATE SET statement creates a named set that remains available throughout the session, and therefore, can be used in multiple queries in a session. For more information, see Creating Session-Scoped Calculated Members (MDX).

You can also define a named set for use by a single query. To define such a set, you use the WITH clause in the SELECT statement. For more information about the WITH clause, see Creating Query-Scoped Named Sets (MDX).

The _Set_Expression_ clause can contain any function that supports MDX syntax. Sets created with the CREATE SET statement that do not specify the SESSION clause have session scope. Use the WITH clause to create a set with query scope.

Specifying a cube other than the cube that is currently connected causes an error. Therefore, you should use CURRENTCUBE in place of a cube name to denote the current cube.

### Scope

A user-defined set can occur within one of the scopes listed in the following table.

Query scope

The visibility and lifetime of the set is limited to the query. The set is defined in an individual query. Query scope overrides session scope. For more information, see Creating Query-Scoped Named Sets (MDX).

Session scope

The visibility and lifetime of the set is limited to the session in which it is created. (The lifetime is less than the session duration if a DROP SET statement is issued on the set.) The CREATE SET statement creates a set with session scope. Use the WITH clause to create a set with query scope.

#### Example

The following example creates a set called Core Products. The SELECT query then demonstrates calling the newly created set. The CREATE SET statement must be executed before the SELECT query can be executed - they cannot be executed in the same batch.

Copy Code

```
CREATE SET [Adventure Works].[Core Products] AS '{[Product].[Category].[Bikes]}'

SELECT [Core Products] ON 0
  FROM [Adventure Works]
```

### Set Evaluation

Set evaluation can be defined to occur differently; it can be defined to occur only once at set creation or can be defined to occur every time the set is used.

STATIC

Indicates that the set is evaluated only once at the time the CREATE SET statement is evaluated.

DYNAMIC

Indicates that the set is to be evaluated every time it is used in a query.

### Set Visibility

The set can be either visible or not to other users who query the cube.

HIDDEN

Specifies that the set is not visible to users who query the cube.

### Standard Properties

Each set has a set of default properties. When a client application is connected to Microsoft Analysis Services, the default properties are either supported, or available to be supported, as the administrator chooses.

| Property identifier | Meaning |
|---|---|
| CAPTION | A string that the client application uses as the caption for the set. |
| DISPLAY_FOLDER | A string that identifies the path of the display folder that the client application uses to show the set. The folder level separator is defined by the client application. For the tools and clients supplied by Analysis Services, the backslash (\\) is the level separator. To provide multiple display folders for a defined set, use a semicolon (;) to separate the folders. |

---

## What is new in OLAP engine in Katmai CTP

_Published 2007-08-26 17:32 · Tags: mdx, katmai_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/08/26/what-is-new-in-olap-engine-in-katmai-ctp.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/08/26/what-is-new-in-olap-engine-in-katmai-ctp.aspx))_

After writing my previous [blog post about dynamic named sets](#mdx-in-katmai-dynamic-named-sets), I received feedback from multiple people saying the same thing: "How come nobody knew about this great new feature for the last 3 months". Now, one of the constant complains about AS2005 was inadequate documentation. Almost two years after AS2005 release, the documentation improved greatly with several BOL Web releases. In the upcoming AS2008 release, all the new features are properly documented in CTP BOL. However, the problem seems to be with the "What's new" documents. They are written at pretty high level and don't list every single small feature. And since there is no easy way to get a diff between BOLs for different releases. Additionally, after July CTP was released, the "What's new in June CTP" document disappeared, or at least I wasn't able to locate it, there is only "What's new in July CTP" document. Therefore there is simply no way for somebody to get list of all changes from AS2005 to Katmai. Therefore, I compiled the list of changes specifically in the OLAP engine only, i.e. I omit both Data Mining and Tools (UI/AMO). Of course, my list is likely to be incomplete, but until there is a real one - better something than nothing.

**Analysis Services Personalization Extensions**

This feature includes:

\- Plug-in extensions to the AS stored procedures

\- Events such as SessionOpened, SessionClosing, CubeOpened, CubeClosing

\- Additions to the server ADOMD.NET object model to enable altering of session state (such as adding calculated members, named sets, KPIs etc)

BOL: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_3devsamp/html/a3e9bc0d-d56d-42a1-9c09-aa93e4f49bb2.htm

CodePlex: [http://www.codeplex.com/MSFTASProdSamples/Wiki/View.aspx?title=SS2008%21Readme%20for%20Analysis%20Services%20Personalization%20Extensions%20Sample&referringTitle=Home](http://www.codeplex.com/MSFTASProdSamples/Wiki/View.aspx?title=SS2008%21Readme%20for%20Analysis%20Services%20Personalization%20Extensions%20Sample&referringTitle=Home)

**MDX: Dynamic sets**

BOL for CREATE SET: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/eff51eeb-5e7e-4706-b861-c57b6f3f89f0.htm

BOL for MDSCHEMA_SETS: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_9trfmisc/html/abb00dc0-2b83-48d6-b2ba-6615c1488d06.htm

Mosha's blog: [http://sqlblog.com/blogs/mosha/archive/2007/08/25/mdx-in-katmai-dynamic-named-sets.aspx](#mdx-in-katmai-dynamic-named-sets)

**MDX: CREATE/DROP KPIs**

BOL for CREATE KPI: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/87618fef-95e5-4dd0-a650-aeb60ccbddcb.htm

BOL for DROP KPI: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/d19c6809-b8a6-459d-8554-b41854f7cc45.htm

**MDX: UPDATE MEMBER statement**

This statement gives ability to modify calculated members on the fly without changing their solve order/pass/calculation precedence. It enables some interesting scenarios.

BOL: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/07ab708d-d165-4fb1-a9f9-fb8197ff0dab.htm

**MDX: CAPTION, DISPLAY_FOLDER, ASSOCIATED_MEASURE_GROUP calculation properties**

Previously it was possible to specify these only through AMO or through XMLA ASSL. Now it is possible to use these inside CREATE MEMBER statement.

BOL: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_6mdxassl/html/49379217-be2c-4139-a206-1168078b9b76.htm

**Backup changes**

In Katmai Backup changed dramatically to feature new storage implementation, improved performance, better scalability and removing limitations around the size of the database and individual files inside database.

BOL: ms-help://MS.SQLCC.v10/MS.SQLSVR.v10.en/s10md_0evalplan/html/aa69c299-b8f4-4969-86d8-b3292fe13f08.htm

Vidas's blog: [http://www.ssas-info.com/VidasMatelisBlog/28_ssas-2008-katmai-upcoming-changes-in-the-next-ctp](http://www.ssas-info.com/VidasMatelisBlog/28_ssas-2008-katmai-upcoming-changes-in-the-next-ctp)

**MDX: CREATE CACHE statement**

Technically this is not a new thing in Katmai, because support for CREATE CACHE/WITH CACHE was introduced in SP2 (previously even though the syntax was accepted, these commands did nothing). However, when I looked at the [list of changes in AS2005 SP2](http://download.microsoft.com/download/2/B/5/2B5E5D37-9B17-423D-BC8F-B11ECD4195B4/WhatsNewSQL2005SP2.htm#BKMK_AnalysisServices), I noticed that this feature was missing there.

SQLCAT blog: [http://blogs.msdn.com/sqlcat/archive/2007/04/26/how-to-warm-up-the-analysis-services-data-cache-using-create-cache-statement.aspx](http://blogs.msdn.com/sqlcat/archive/2007/04/26/how-to-warm-up-the-analysis-services-data-cache-using-create-cache-statement.aspx)

P.S. I have a feeling that I forgot something, if I will remember, I will update this entry.

---

## Moving averages in MDX

_Published 2007-09-04 14:29 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/04/moving-averages-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/04/moving-averages-in-mdx.aspx))_

Moving averages is an important statistical technique for analyzing [time series](http://en.wikipedia.org/wiki/Time_series) data. It is often used to do [forecasting](http://en.wikipedia.org/wiki/Forecast) or [trend estimations](http://en.wikipedia.org/wiki/Trend_estimation), and it is especially popular for analyzing financial data. There are many different types of moving averages, from simple to weighted to exponential etc. "[Moving average](http://en.wikipedia.org/wiki/Moving_average)" article in Wikipedia is a good starting point to learn about them. In this article we will discuss the implementation of moving averages in MDX.

#### Simple Moving Average

The classic way to compute moving average is explained in my "[Fast Track to MDX](http://www.amazon.com/Fast-Track-MDX-Mark-Whitehorn/dp/1846281741)" book, chapter 8. Translated to Adventure Works example, the moving average over last 12 months for the [Internet Sales Amount] can be written as following:

```
Avg(
  [Ship Date].[Month Name].CurrentMember.Lag(11):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
)
```

Here we use Lag function to go 11 months back, then put a range from that 11 months ago month to the current one, and compute average over it. To get a sense how moving average behaves when we look at last 12, 6 or 3 months, we can run the following query:

```
WITH
 MEMBER [Measures].[SMA12] AS Avg(
  [Ship Date].[Month Name].CurrentMember.Lag(11):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
 )
 MEMBER [Measures].[SMA6] AS Avg(
  [Ship Date].[Month Name].CurrentMember.Lag(5):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
 )
 MEMBER [Measures].[SMA3] AS Avg(
  [Ship Date].[Month Name].CurrentMember.Lag(2):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
 )
SELECT
 {[Measures].[Internet Sales Amount], [Measures].[SMA12], [Measures].[SMA6], [Measures].[SMA3]} ON 0
 ,[Ship Date].[Calendar].[Month] ON 1
FROM [Adventure Works]
```

And it's result can be seen in the graph below :

[Image: image](http://www.mosha.com/msolap/images/sma.png)

The above formulas for moving average are straightforward. In fact, the BIDS in the Calculation tab, at the left side of the screen has a Templates tab, which contains templates for common calculations. Moving average is among them, and the MDX code in the template is the same as above:

```
//
/*Returns the average value of a member over a specified time interval.*/
CREATE MEMBER CURRENTCUBE.[MEASURES].[Moving Average]
AS Avg
(
   [<<Target Dimension>>].[<<Target Hierarchy>>].CurrentMember.Lag(<<Periods to Lag>>) :
   [<<Target Dimension>>].[<<Target Hierarchy>>].CurrentMember,
   [Measures].[<<Target Measure>>]
)

// This calculation returns the average value of a member over the specified time interval.
            ,
FORMAT_STRING = "Standard";
```

The use of MDX function Avg here is justified, because we are talking about moving average. However, we should note how the Avg function treats cells with NULL value. For the compatibility with Excel, when the cell contains no value, i.e. it contains NULL, Avg treats it as if the cell didn't exist. I.e. it doesn't count this cell in the total number of cells to be used in the denominator. If such behavior is not desirable, instead of Avg(set, exp) one could write Sum(set, exp)/Count(set). Our example then will become

```
Sum(
  [Ship Date].[Month Name].CurrentMember.Lag(11):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
)
/
Count([Ship Date].[Month Name].CurrentMember.Lag(11):[Ship Date].[Month Name])
```

Or, if it is OK to ignore the values near the beginning of the Time dimension, then instead of Count() we can write the constant 12 in the denominator

```
Sum(
  [Ship Date].[Month Name].CurrentMember.Lag(11):[Ship Date].[Month Name],
  [Measures].[Internet Sales Amount]
) / 12
```

If the difference in semantics w.r.t. NULL treatment between Avg and Sum is not important (for example, it is known that NULLs won't happen anyway), then Sum is always preferable in Analysis Services 2005, since it can have better performance.

Speaking of performance, let's see how well this expression behaves. [Teo Lachev](http://prologika.com/CS/blogs/blog/default.aspx) have provided the query below as an Adventure Works compatible example showing problematic performance:

```
WITH MEMBER [Measures].[SMA12] AS
 Sum
 (
        [Ship Date].[Calendar].CurrentMember.Lag(11):[Ship Date].[Calendar],
        [Measures].[Internet Sales Amount]
 )
  /
 Count([Ship Date].[Calendar].CurrentMember.Lag(11):[Ship Date].[Calendar])
SELECT [Measures].[SMA12] ON 0,
[Customer].[Customer].[Customer].Members on 1
FROM [Adventure Works]
WHERE ([Ship Date].[Calendar].[Month].&[2004]&[8])
```

This query executes for about 13 seconds on my laptop. This is definitely too long - there are about only 18,484 customers in Adventure Works, and since we are getting data for 12 months - it would still be about 17,000 cells per second, which is suspiciously low. What is even more interesting, is if we compare this to the calculation for running sum from [my blog entry](#performance-of-running-sum-calculations-in-sp2), we will get the following queries to compare:

```
WITH MEMBER [Measures].[Sum 12] AS
Sum
(
        [Ship Date].[Calendar].CurrentMember.Lag(11):[Ship Date].[Calendar],
        [Measures].[Internet Sales Amount]
)
SELECT [Measures].[Sum 12] ON 0,
[Customer].[Customer].[Customer].Members on 1
FROM [Adventure Works]
WHERE ([Ship Date].[Calendar].[Month].&[2004]&[8])

WITH MEMBER [Measures].[RSum] AS
Sum
(
        [Ship Date].[Calendar].[Month].Item(0):[Ship Date].[Calendar],
        [Measures].[Internet Sales Amount]
)
SELECT [Measures].[RSum] ON 0,
[Customer].[Customer].[Customer].Members on 1
FROM [Adventure Works]
WHERE ([Ship Date].[Calendar].[Month].&[2004]&[8])
```

It is immediately clear from here that the only difference between the two queries is .Item(0) instead of Lag(11), i.e. running sum query sums up all the months from the beginning of the time, while the first query only looks at most recent 12 months. The common sense would tell us that the first query should execute faster, because it looks at less data (12 months vs 38 months). Yet, the first query takes 13 seconds, and the second one takes only 1.3 seconds - completely against the common sense.

To understand what's going on here, let's take a look at the performance counters. The interesting counter here to watch is MSAS 2005: MDX\\Total calculation covers. When we execute the first query, it goes to 18487. But for the second query it stays low at 4. The high number of calculation covers is a clear indication that something went wrong with the execution plan. As we know, AS2005 query optimizer has two major modes in which it evaluates subspaces - the one I used to call "bulk evaluation mode" (it Katmai marketing materials this mode received an official name - "block computation") and cell by cell mode. (If you are interested in detailed explanations on these modes and other internals of the execution plans it might be worthwhile attending my [preconference session](https://www.sqlpass.org/summit/Pages/Pre-Conference.aspx) "Deep Dive into MDX" on PASS 2007 summit in two weeks). But even in the cell by cell mode, the number of calculation covers should have been smaller. Number 18487 is suspiciously close to the number 18484, which is number of customers, which leads us to assumption that there was calculation cover created for every customer. Running query trace with "Query Subcube Verbose" enabled confirms this assumption - we see SE subcube query generated for every single customer. The conclusion is that use aggregation function such as Aggregate or Sum over a range set which uses Lag function produces horrible execution plan. Lag by itself is not a bad function, but in this combination, AS2005 misses good query plan. This particular scenario, as well as many others is fixed in Katmai, but what can we do in the meantime ? We could work around use of Lag function and use another MDX function which will position us on the desired member. The most obvious function to do that is ParallelPeriod.

The query rewritten to use ParallelPeriod will look the following:

```
WITH MEMBER [Measures].[SMA12] AS
 Sum
 (
        ParallelPeriod([Ship Date].[Calendar].[Month],11):[Ship Date].[Calendar],
        [Measures].[Internet Sales Amount]
 )
 /
 Count(ParallelPeriod([Ship Date].[Calendar].[Month],11):[Ship Date].[Calendar])
SELECT [Measures].[SMA12] ON 0
,[Customer].[Customer].[Customer].Members on 1
FROM [Adventure Works]
WHERE ([Ship Date].[Calendar].[Month].&[2004]&[8])
```

And it executes in about 1 second.

#### Weighted Moving Average

Weighted moving average (WMA) is moving average where the values for the previous time periods are multiplied by weight before being summed up. Usually, the more recent time periods get bigger weight. One very common distribution of weights is when they decrease arithmetically, i.e. WMA is computed by the following formula:

[Image: image](http://upload.wikimedia.org/math/8/5/c/85cee6e5c05fb9cf3f1300d5dc5ab0d1.png)

The denominator is a simple arithmetic progression which can be calculated using the following formula:

[Image: image](http://upload.wikimedia.org/math/f/3/1/f3147df7441c3934a59d03c525c69759.png)

How can we implement this formula in MDX ? There are several possible solutions. The most straightforward one is during iteration over the set to check the position inside the set and multiply by the appropriate weight. AS2005 added a new MDX function to get the index of tuple during iteration over the set - CurrentOrdinal. For the 6 month WMA the MDX will look like following:

```
WITH MEMBER Measures.WMA6 AS
  Sum(
    ([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember) as Iter,
    Iter.CurrentOrdinal * [Measures].[Internet Sales Amount]
  ) / (6*7/2)
  , FORMAT_STRING = 'Currency'
SELECT {[Measures].[Internet Sales Amount], Measures.WMA6} ON 0
, [Ship Date].[Calendar].[Month].MEMBERS on 1
FROM [Adventure Works]
```

Here _n=6_, therefore _n\*(n+1)/2 = 21_. However, this gives inaccurate results at the beginning of Time, for the first 5 months, since the set actually contains less then 6 members in it. If this is important, the formula can be rewritten to be more precise:

```
WITH
 MEMBER Measures.WMA6 AS
  Sum(
    ([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember) as Iter,
    Iter.CurrentOrdinal * [Measures].[Internet Sales Amount]
  )
  /
  (  Count([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember)
   *(Count([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember)+1)
   /2
  )
  , FORMAT_STRING = 'Currency'
SELECT {[Measures].[Internet Sales Amount], Measures.WMA6} ON 0
, [Ship Date].[Calendar].[Month].MEMBERS on 1
FROM [Adventure Works]
```

We can improve this a little by explicitly caching the common subexpression so it will be calculated only once (more on caching techniques during "Deep dive to MDX" PASS preconference session):

```
WITH
 MEMBER Measures.IterCount AS Count([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember), VISIBLE = false
 MEMBER Measures.WMA6 AS
  Sum(
    ([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember) as Iter,
    Iter.CurrentOrdinal * [Measures].[Internet Sales Amount]
  )
  /
  (IterCount*(IterCount+1)/2)
  , FORMAT_STRING = 'Currency'
SELECT {[Measures].[Internet Sales Amount], Measures.WMA6} ON 0
, [Ship Date].[Calendar].[Month].MEMBERS on 1
FROM [Adventure Works]
```

Now, let's play a closer attention to the results of this query. If we look at the numbers, we will notice, that they seem to be way too big. In fact they are exactly 10,000 times bigger than what they are supposed to be ! This is a known bug in AS2005 with respect to the mathematical operations with Currency data type. Until this bug is fixed, we will have to compensate for it by dividing the result by 10,000:

```
WITH MEMBER Measures.WMA6 AS
  Sum(
    ([Ship Date].[Calendar].Lag(6):[Ship Date].[Calendar].PrevMember) as Iter,
    Iter.CurrentOrdinal * [Measures].[Internet Sales Amount]
  ) / 21 / 10000
  , FORMAT_STRING = 'Currency'
SELECT {[Measures].[Internet Sales Amount], Measures.WMA6} ON 0
, [Ship Date].[Calendar].[Month].MEMBERS on 1
FROM [Adventure Works]
```

#### Exponential Moving Average

Exponential moving average (EMA) is a special case of WMA, where the weights decrease exponentially. There are few variations on the exact formula, below is one common definition:

[Image: image](http://upload.wikimedia.org/math/3/4/2/3422cc705bde2398c0b1de1e91827c12.png)

The parameter "alpha" is called smoothing factor, and it relates to the number of periods to go back in the moving average computation as

[Image: image](http://upload.wikimedia.org/math/0/c/3/0c3be7f0484ec9ee2888b7b2cb901dc1.png)

Since the above definition is a recursive one, we can write this in MDX using recursion as well:

```
WITH
 MEMBER Measures.Alpha AS 2/(6+1)
 MEMBER Measures.EMA6 AS
  IIF( [Ship Date].[Calendar].CurrentMember IS [Ship Date].[Calendar].CurrentMember.Level.Members(0)
       ,[Measures].[Internet Sales Amount]
       ,[Measures].[Internet Sales Amount]*Alpha + (Measures.[EMA6], [Ship Date].[Calendar].PrevMember)*(1-Alpha) )
  , FORMAT_STRING = 'Currency'
SELECT {[Measures].[Internet Sales Amount], Measures.EMA6} ON 0
, [Ship Date].[Calendar].[Month].MEMBERS on 1
FROM [Adventure Works]
```

Recursive calculations are not efficient in AS2005, since query optimizer doesn't know how to optimize them. In order to improve performance, the EMA can be rewritten using non-recursive approach. The math works out to the following formula:

[Image: image](http://upload.wikimedia.org/math/0/1/2/012481cfc4b00bbce1ec7b56522dbea1.png)

I leave the translation of this formula into MDX as an exercise for the reader.

The chart below shows comparison between SMA, WMA and EMA in a graphical way.

[Image: image](http://www.mosha.com/msolap/images/moving_averages.png)

---

## Outline of the 'Deep dive to MDX' PASS presentation

_Published 2007-09-06 00:05_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/06/outline-of-the-deep-dive-to-mdx-pass-presentation.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/06/outline-of-the-deep-dive-to-mdx-pass-presentation.aspx))_

My [PASS presentation](https://www.sqlpass.org/summit/Pages/Pre-Conference.aspx) is quickly approaching. Currently there are about twice as many people registered for it than I thought there will be. I am getting a little nervous about it. After all, 7 hours is a lot of time, and I am not sure what people expect from this session. Since there is still time to make changes, I decided to publish the tentative outline of the presentation here, in the hope to get more feedback. The outline is not final, the order of subjects will change for sure, but this should give a good idea what to expect from the session. If this isn't what you had in mind - there is still time to cancel and go for another session. (For example, I think about half of the presentation is based on former blog entries (although somewhat expanded), so if you read all my blogs, then you already know at least half the content).

Introduction

Architecture

- SE and FE

Subcube

- Granularity
- Single grain/mixed grain
- Slice
- DataIDs
- OR slice
- Slice below granularity
- Arbitrary shape

SE

- Architecture
- Sonar
  - Cache Ratio

SE Measure group Cache

- Cache registry
- Aggregate & Filter from cache
- Prefetching
- Cache sharing
  - Slice below granularity
  - Visual totals
  - Subselects
  - Arbitrary shapes
- Spliting measure group
  - MDX stiching
- CREATE CACHE

SE query plan

- Aggregations
- Scan vs. indexes
- Bitmap indexes
- Segment compression
- Arbitrary shapes
  - Normalize mixed grain with Descendants
- Partitions
  - Slice
  - Autoslice
  - OR slice

SE dimensions

- Natural vs. unnatural hierarchies
- Dimension cache

FE

- Architecture

FE Cache

- Global scope
  - Security
    - Dynamic
  - Username
  - Dynamic functions
  - Sprocs
    - Non deterministic functions
  - Outline calcs
- Session/query scope
  - Visual totals/subselects
    - Hidden members
  - Calculations
- Registry vs flat MCache
- Subselect visual totals & overwrite history

MDX Caching techniques

- Value caching
  - Subexpressions
  - KPI/cell security/calc properties
- Member caching
  - Today
  - Tuple caching
  - Dynamic
- Set caching
  - Static/dynamic/alias

FE execution

- Sonar
- Calc covers
  - Calculate

FE execution plans

- Cell by cell
- Bulk evaluation (aka block computation mode)
  - Space transformations
  - Space partitioning

Forcing block mode

- Optimized MDX functions
  - Static literal references
- Dense vs. sparse subcubes
  - Multiplication
  - ValidMeasure vs. IgnoreUnrelatedDimensions
  - Writing over NULLs
- Conditional execution
  - IIF vs. IF vs. SCOPE
- Imprecise Sonar subcubes
  - Cache Ratio
  - Hidden members
- NON_EMPTY_BEHAVIOR
- “Cache Policy”

Aggregate function

- Implicit aggregations
  - Calcs on leaves
  - No cascading
- Single tuple set
- Arbitrary shapes
  - No NonEmpty
- Space partitioning

Scenarios

- Ratios
- Comparison to previous period
- Running sum
- Inventory
- Moving average

Non Empty

- Sonar
- SE data
- Calculated members
- Calculated measures
  - NON_EMPTY_BEHAVIOR
- Calculations

Exists and Autoexists

- Autoexist
  - cell
- Single dimension
- Multi-dimension
  - Position in crossjoin
- Arbitrary shapes

MDX

Sequence

- Bootstrapping
- MDX Script
  - Static vs. Dynamic statements
  - Calculation properties
- Personalization extensions

Sets

- Iterator pipelining
- Containers
- Rankers
- Enumerated set and Materialization
- Crossjoin
  - cannot operate on a set with more than 4,294,967,296 tuples
- Not materializable sets

Strong hierarchies

- Attribute relationships
- Diamond shape
- Decoding attributes
- Cube space
- Non-idempotence of CurrentMember

MDX in UDM

- Existing vs. Descendants
- Strong hierarchies vs. User hierarchies

Calculation precedence

- History
- SOLVE_ORDER
- Pass
- Implicit aggregations
- MDX Script order
  - CREATE MEMBER vs. CREATE
- Outline calcs
- Aggregate over calc measures
- WHERE
- Visual totals
- SCOPE_ISOLATION

Calculated members

- Non-aggregatable
  - Multiselect on assignment
- Inside subcubes
  - Excel 2007

WHERE vs. subselects

- What WHERE does
- What subselect does
- Implicit Exists
- Coordinate overwrites
  - Overwrite history

Multiselect

- WHERE
  - Existing
- Classic
- Subselects

Semiadditive measures

- LastNonEmpty
  - RunningSum + LastChild
  - Manual with member caching
- AverageOfChildren

Security

- Dimension security
  - Orthogonal design
- Cell security
- Dynamic security

Dimension query

- How to query dimension
  - Dimension cube
- Exists
- Filter
  - Enumeration
  - NonEmpty
  - Extract
  - Non SE materializable
- Search
- Internal VBA
- LIKE

Stored procedures

- Best practices
- ASSP project

---

## PASS Presentation canceled :(

_Published 2007-09-16 22:10_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/16/pass-presentation-canceled.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/16/pass-presentation-canceled.aspx))_

I am very upset about it, but my tomorrow's PASS preconference presentation isn't going to happen. My flight to Denver today was canceled, after having spent few hours in Seattle airport I realized that there was absolutely no way for me to get to Denver before tomorrow morning. I went through all airlines, asking for any flight, any connection, and every other flight was full and sold out. I apologize to everybody who registered for this presentation. I hope PASS will be able to accommodate you for another session. I am very upset, for I have spent lots of time during last month preparing for this presentation. I believe that I gathered plenty of unique material not available anywhere else, knowledge that would have benefited MDX practitioners. I even developed a new tool (code name 'MDX Studio'), especially for this presentation, which features MDX expression debugger, MDX query execution performance monitor and attribute overwrite viewer - this was supposed to be a surprise announcement during my presentation. If only PASS was in Seattle, just like last year, and year before that.

Anyway, I apologize again, and once I calmed down, I will start thinking about other ways to share the content of the presentation. It will take me months to write all of it down, so I hope another opportunity for speaking will come soon again, this time in Seattle or somewhere close, like Vancouver or Portland - where I could just drive...

---

## Announcing MDX Studio CTP1 (v0.1 Alpha)

_Published 2007-09-18 23:39 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/18/announcing-mdx-studio-ctp1-v0-1-alpha.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/18/announcing-mdx-studio-ctp1-v0-1-alpha.aspx))_

Redmond, WA September 18, 2007 - Mosha Pasumansky today announced the immediate availability of MDX Studio Community Technology Preview (CTP) 1, version 0.1 Alpha.

MDX Studio is tool which helps users of Microsoft Analysis Services to analyze complex MDX expressions, monitor performance characteristics of MDX queries and get insight into how MDX interacts with other UDM features such as attribute relationships. MDX Studio provides unique visualization representation of MDX expression and allows the user to interact with different stages of MDX execution. MDX Studio is aimed to be compatible with all the versions of Microsoft OLAP servers - OLAP Services 7.0, Analysis Services 2000, SQL Server Analysis Services 2005 and SQL Server Analysis Services 2008 (codename Katmai).

The licensing terms were not disclosed, however Mosha has explicitly noted, that everybody who was registered for the 'Deep Dive to MDX' preconference presentation at PASS 2007 summit will have lifetime eligibility for free copy for all future versions of MDX Studio.

The MDX Studio CTP1 v0.1 Alpha can be downloaded from [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.1](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.1) (if this SkyDrive thing actually works). Mosha Pasumansky welcomes all the feedback, but especially critique and bug reports. The current 0.1 Alpha version is pretty much work in progress, with many features not yet implemented (for example query execution is synchronous and Cancel doesn't work, drag and drop is almost non-existing etc).

The brief explanation of how this thing works follows:

MDX Studio is very similar to SSMS, but with deeper focus on MDX. It includes connection string builder which allows user to specify different connection string properties categorized in groups - Security, MDX Semantics, Performance Hints etc.

Below is a screenshot of query execution in MDX Studio. Note, that on the left hand side, some of the useful Perfmon counters are automatically computed as deltas for just this query. Counters can be configured through Tools -> Options -> Perfmon menu.

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXQueryExecute.png)

Perhaps most important feature of MDX Studio is behind the "Parse" button. In SSMS, it simply validates that the MDX query is syntactically correct. MDX Studio doesn't support yet parsing of MDX SELECT queries or other MDX commands, but it supports parsing of MDX expressions. Below is sample screenshot of the parse tree for the expression of simple calculated member which computes Reseller Sales Amount for all products containing string "Front" in their names.

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXParseTree.png)

But what is more interesting, the user can now interact with this tree and see how each subexpression evaluates. Let's position the cursor on CurrentMember node under Descendants. We see in the Results pane, that this current member evaluates to Components member. Note the 'Current Context' window on the right hand side, where user can change the coordinates of the current context, thus affecting results of the MDX expression evaluation.

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXDebugCurrentMember.png)

Next, let's move cursor on Descendants, and see what it evaluates to. The Results pane now displays the set which is result of applying Descendants to the Components member.

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXDebugDescendants.PNG)

Let's make things even more interesting. We are running Filter over this Descendants set which checks boolean expression. Let's see what it evaluates to. MDX Studio understands that the boolean condition needs to be evaluated in the context of iteration over Descendants set, therefore the result looks like below:

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXDebugGT.PNG)

Let's dig in deeper. Why some of the comparisons are true and other false. Now we can look inside boolean expression, and position cursor over VBA!Instr function. Again, MDX Studio is intelligent enough to show how Instr evaluates over the set inside Filter:

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXDebugInstr.png)

We could go on and on with this. Once we computed Filter, we now can see how Sum was calculated:

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXDebugSum.png)

Hopefully this gives an idea what MDX Expression debugger is capable of doing.

Lastly, there is a handy "Coordinates" button, which allows the user to see effect of applying strong hierarchies. Here is a screenshot which shows how August 2003 decodes other attributes:

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXCoordAugust.png)

Of course, it is possible to use any MDX expression here as well. So if we will add FirstChild, we will get to the August 1st 2003:

[Image: image](http://www.mosha.com/msolap/MDXStudio/v0.1/screenshots/MDXCoordFirstChild.png)

There are plenty of plans for new features (like support for MDX Scripts) and finishing existing features, but at this point I believe there is enough functionality implemented to start sharing it with the community and gathering the feedback. Please let me know what do you think, what do you like and again, especially what you don't like so I can fix it.

---

## MDX Studio v0.1.1 update

_Published 2007-09-19 09:50_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/19/mdx-studio-v0-1-1-update.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/19/mdx-studio-v0-1-1-update.aspx))_

Yesterday [announcement of MDX Studio](#announcing-mdx-studio-ctp1-v01-alpha) has generated lots of feedback, and I would like to thank everybody for taking your time to try this early version. Below I address most of the comments I received:

1\. The error that got reported most is "Category not found" during execution of MDX query. I believe this error is due to inability to query perfmon counters. I will appreciate if people who run into this problem will check whether they get AS perfmon counters in the perfmon application. Especially the ones under "MSAS 2005:MDX", "MSAS 2005:Cache" and "MSAS 2005:Memory" categories.

In the meantime I have implemented a workaround, if some of the counters are not found, the query will still execute. The updated version is v0.1.1 and can be downloaded from [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.1.1](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.1.1)

This should unblock MDX query execution piece. However, MDX query execution is the least interesting aspect of MDX Studio. There are dozens of tools which allow MDX query execution, and SSMS does this just fine. The real power of MDX Studio is under the Parse button and inside MDX expression debugger. Both these features are not affected by the perfmon issue, and I am very interested to get feedback on them.

2\. Skydrive is not available in all countries, so MDX Studio cannot be downloaded. If your country is excluded from Skydrive beta, you can download MDX Studio from [www.mosha.com/msolap/MDXStudio/v0.1.1/MDXStudio.exe](http://www.mosha.com/msolap/MDXStudio/v0.1.1/MDXStudio.exe)

3\. Color coding doesn't work. How did I get pretty colors in the screenshots ?

Yes, color coding is not implemented yet. I wrote the queries in SSMS and copy pasted them into MDX Studio. Since MDX Studio still lacks many features (like functional drag and drop, color coding, open/save), I find it easier to write queries in SSMS and paste them back.

4\. Drag and drop from metadata tree drops object caption instead of object unique name.

Thanks - this will be fixed in the future release.

5\. Perfmon tab to show which aggregates were hit.

Cannot get this info through perfmon, but can get it from elsewhere. This will probably take a while until it is implemented.

6\. Problem on Vista with error: Access to the registry key 'Global' is denied.

It worked on at least one another Vista installation, so I am not sure what the problem here. MDX Studio doesn't try to access registry directly

7\. Not everything works with AS2000.

I need to do more testing with AS2000.

Thanks again.

---

## MDX Studio forum

_Published 2007-09-19 18:02_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/19/mdx-studio-forum.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/19/mdx-studio-forum.aspx))_

Two dot releases of MDX Studio generated unusually high level of feedback both in email and in the comments in both mirrors of my blog (at [sqljunkies](http://www.sqljunkies.com/Weblog/mosha) and at [sqlblog](http://sqlblog.com/blogs/mosha)). In order to keep these and future discussions more structured and not to pollute my blog with lots of noise about every little feature and bug in MDX Studio, I would like to move these discussion to the proper forum. [Vidas Matelis](http://www.ssas-info.com/VidasMatelisBlog/) was kind enough to offer his site to host this forum. From now on, please post suggestions, bug reports and all other comments about MDX Studio in the MDX Studio forum at [http://www.ssas-info.com/forum/MdxStudio](http://www.ssas-info.com/forum/MdxStudio). You don't have to register in order to post (although you may if you want to). I will monitor this forum closely, and will post all the future updates there. I will still announce major version releases of MDX Studio in this blog for those who don't want to suffer through the beta testing and want to get the finished and polished product.

---

## How to detect subselect inside MDX calculations (aka Multiselect in Excel 2007)

_Published 2007-09-26 20:38 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/09/26/how-to-detect-subselect-inside-mdx-calculations-aka-multiselect-in-excel-2007.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/09/26/how-to-detect-subselect-inside-mdx-calculations-aka-multiselect-in-excel-2007.aspx))_

The subject of multiselect friendly calculations is a popular one in forums. I have written about it before here, here and [here](#counting-days-in-mdx). In February 2008 I will write a blog which will give a definite answer on how AS2008 will deal with it (which is follow up on this [post](#i-need-your-help-or-how-to-make-multiselect-work-seamlessly-in-mdx)). But in the meantime, questions about AS2005 keep coming. By now, most people realize that it is possible to detect presence of set in WHERE clause by using EXISTING operator, which takes care of multiselect queries generated by Excel 2003 and other tools. However, Excel 2007 for multiselect uses subselects which are stealthier, their presence cannot be detected neither by EXISTING nor by any other MDX function. The standard answer for detecting subselects always was to use query scoped named sets, because they are subject of implicit autoexist with subselects. However, this approach isn't applicable to Excel 2007, since it is up to Excel 2007 to generate MDX queries, and the user can only control the expression for the calculation inside MDX Script.

So the question that gets asked is "Is it possible in AS2005 to detect and obtain subselect restriction from the MDX calculation?". Up until now the answer to this question was "No". I have thought about it, and I found a way how to make the answer to this question "Yes". I must warn, that the solution is neither elegant nor efficient, and probably is mostly of the theoretical interest. I wouldn't recommend using it in the real implementation. Still, it is interesting one in my opinion.

Let's start with the assumption, that the lowest attribute on which multiselect is possible has only few members. More precisely it should have 63 or less members. We will see how we can lift this limitation later, but for now let's go with it. For our example, we will choose [Ship Date].[Calendar Year] attribute, which only has 4 members. For the calculation itself, let's pick example of calculating the maximum yearly sales. The classic formula for this is below:

```
Max(Descendants([Ship Date].[Calendar].CurrentMember, [Ship Date].[Calendar].[Calendar Year]), [Measures].[Internet Sales Amount])
```

Indeed, if we run the following query

```
WITH
 MEMBER Measures.[Max Yearly Sales] AS Max(Descendants([Ship Date].[Calendar].CurrentMember, [Ship Date].[Calendar].[Calendar Year]), [Measures].[Internet Sales Amount])
SELECT
{Measures.[Max Yearly Sales]} ON 0
FROM (
 SELECT  { [Ship Date].[Calendar].[Calendar Year].&[2001], [Ship Date].[Calendar].[Calendar Year].&[2003] } ON 0
 FROM [Adventure Works])
```

When we run this query, the result is $10,158,562.38. Quick check query:

```
SELECT {[Measures].[Internet Sales Amount]} ON 0
, [Ship Date].[Calendar].[Calendar Year] ON 1
FROM [Adventure Works]
```

it shows that the number we got was actually for year 2004. But it wasn't even included by our subselect restriction which covered 2001 and 2003 only. So how does the solution works. First, we create another small table (or named query in DSV) which looks like following:

| Year | Encoding |
|---|---|
| 2001 | 1 |
| 2002 | 2 |
| 2003 | 4 |
| 2004 | 8 |

In general case we want to list every member in the lowest attribute by which the multiselect is expected, and assign values which are powers of 2. The idea here is that each member then gets assigned a bit in the 64-bit representation of the integer. Adding Encoding values for different members will be equivalent for OR'ing their representative bits.

Next we build a small measure group off this table, by linking Year column to the [Calendar Year] attribute in the [Ship Date] dimension, and Encoding is used as a measure with Aggregation Funciton Sum. But due to a special nature of Encoding values, the Aggregation Function here really behaves as OR.

This is the root of the idea. When there is a subselect restriction, all physical measures get automatic Visual Totals applied to them if the coordinate [Calendar Year] hasn't been overwritten by formula. Applying Visual Totals to the Encoding measure will mean that it will be equal to a number, which has bits set to 1 only for those members which participated in subselect ! Now all we need to do is to decode back from the bitmask to the MDX set. It may seem that the easiest way to do it is to run Filter over [Calendar Year] and do filtering by AND'ing bitmasks. However, this won't work, since using Filter over [Calendar Year] will cause [Calendar Year] attribute to be overwritten, and Visual Totals won't get applied - the trick won't work. Therefore, we need to do something a little more sophisticated - write a special purpose stored procedure which will behave exactly like Filter, only without coordinate overwrite. Such stored procedure is simple to write, below is the full source code for it:

```
        public Set DecodeSet(Set set, System.UInt64 Encoding)
        {
            SetBuilder sb = new SetBuilder();
            System.UInt64 bit = 1;
            foreach (Tuple t in set.Tuples)
            {
                if ((bit & Encoding) != 0)
                    sb.Add(t);

                bit *= 2;
            }

            return sb.ToSet();
        }
```

Now, the expression for the calculated member will look like

```
Max(ASSP.ASStoredProcs.Util.DecodeSet([Ship Date].[Calendar].[Calendar Year], [Measures].[Encoding]), [Measures].[Internet Sales Amount])
```

And we can verify that it works correctly by running the following query:

```
WITH
 MEMBER Measures.[Max Yearly Sales] AS Max(ASSP.ASStoredProcs.Util.DecodeSet([Ship Date].[Calendar].[Calendar Year], [Measures].[Encoding]), [Measures].[Internet Sales Amount])
SELECT
{Measures.[Max Yearly Sales]} ON 0
FROM (
 SELECT  { [Ship Date].[Calendar].[Calendar Year].&[2001], [Ship Date].[Calendar].[Calendar Year].&[2003] } ON 0
 FROM [Adventure Works])
```

This is nice, now back to the case when we have more than 63 members for the attribute. For example, we want to go over days, not over years, and in Adventure Works we have 4 years worth of data, which translates to 1158 days. 1158 > 63. Well, the only solution in this case is to break the attribute into groups of 63 members and assign dedicated measure to each group. In our case this makes 19 new measures. It is not pretty, but at least it can be automated. The sproc will have to change to accept set as a second parameter, where the formula will pass MeasureGroupMeasures("ShipDateMultiselect"), and sproc will have to make nested loops in order to move to the right member for the right measure. The exact code is left as exercise to the reader, if the reader is still interested.

---

## Optimizing Count(Filter(...)) expressions in MDX

_Published 2007-11-22 01:23 · Tags: performance, mdx, katmai_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/11/22/optimizing-count-filter-expressions-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/11/22/optimizing-count-filter-expressions-in-mdx.aspx))_

As the readers of my blog know, bulk evaluation mode (called "block computation mode" in Katmai) delivers much better performance in MDX than the cell-by-cell evaluation mode. Therefore the most important optimization technique with MDX in Analysis Services is to rewrite MDX in such a way that makes block computations possible. Easy to say, but not always easy to do. With the release of Katmai's CTP5, Microsoft published the [BOL article](http://msdn2.microsoft.com/en-us/library/bb934106(SQL.100).aspx) outlining conditions when block computations are and are not possible. Chris Webb picked on this article and mentioned in his [blog](http://cwebbbi.spaces.live.com/blog/cns!7B84B0F2C239489A!1502.entry), that "_the list of set functions is a bit limited (where is Filter?)_". In reply I said that I didn't think that Filter function was that common inside the MDX calculations, but [Greg Galloway](http://www.artisconsulting.com/Blogs/tabid/94/BlogId/3/Default.aspx) immediatelly came up with a good example, one that involves Count(Filter(...)). This is indeed a common calculation - every time we want to know how many entities are there which satisfy certain condition. (Greg's example was to find out how many physicians performed 10 or more cases during certain time period.)

Let's build an example using Adventure Works sample cube and see how we can optimize it. In Adventure Works terms, our task would be to find the number of products which had more than 5 orders placed over the Internet. Such calculation can be written as

```
Count(Filter([Product].[Product].[Product], [Measures].[Internet Order Quantity] > 5))
```

Indeed, neither in AS2005 nor in AS2008 the Filter function is optimized to work in the block computation mode, therefore the query involving this calculation will execute in the cell by cell mode:

```
WITH MEMBER [Measures].[High Volume Products Count] AS
 Count(Filter([Product].[Product].[Product], [Measures].[Internet Order Quantity] > 5))
SELECT [Customer].[Customer Geography].[Country] ON 0
, [Date].[Calendar].[Date].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Measures].[High Volume Products Count]
```

If we execute this query in [MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm), we will get the following stats:

```
Time             : 30 sec 781 ms
Calc covers      : 4
Cells calculated : 4217436
Sonar subcubes   : 2
SE queries       : 1
Cache hits       : 1
Cache misses     : 1
Cache inserts    : 1
Cache lookups    : 2
Memory Usage KB  : 4160
```

The best hint here that this query indeed executed in the cell-by-cell mode (beyong the slow execution time) is value of "Cells calculated" perfmon counter. Now, the way most people approach optimization for such MDX is trying to reduce the number of cells to iterate. One way to do it is to eliminate manually all the empty cells from Filter. I.e., if value of [Internet Order Quantity] is NULL for certain product, it is definitely less than 5. With this in mind, one possible rewrite for the query would be

```
WITH MEMBER [Measures].[High Volume Products Count] AS
 Count(Filter(
  Exists([Product].[Product].[Product],,"Internet Sales")
  ,[Measures].[Internet Order Quantity] > 5))
SELECT [Customer].[Customer Geography].[Country] ON 0
, [Date].[Calendar].[Date].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Measures].[High Volume Products Count]
```

Here Exists inside Filter eliminates the empty space. Let's run this again in MDX Studio and look at the new stats

```
Time             : 12 sec 46 ms
Calc covers      : 954
Cells calculated : 50036
Sonar subcubes   : 7900
SE queries       : 7899
Cache hits       : 7899
Cache misses     : 1
Cache inserts    : 1
Cache lookups    : 7900
Memory Usage KB  : 43936
```

The time indeed decreased, from 30 seconds to 12 seconds. This is good, but something doesn't add up. The number of cells went down from 4 million to only 50 thousands, i.e. about 85 times, yet the execution time decreased by only 2 times. The explanation is that putting Exists (or NonEmpty) inside MDX calculation is usually a bad idea - since now for every cell, there is an SE query being sent (it can be seen through "Query Subcube" event in trace too). In our case there were 7900 such queries sent. Because the set inside Exists was always the same and the context was fixed, only 1 such query actually had to go to disk, and other 7899 hit the cache, yet the overhead of issuing SE query is non-trivial, even when it is answered from the cache.

Conclusion is that even though we get some performance gain from this approach, it doesn't play well with the rest of the system, and only drives us further from the goal of switching to the superior block computation mode. We need to rewrite the calculation in such a way that we eliminate Filter. Fortunately, it is possible to do. Let's recall that Count function returns number of tuples in the set, and Filter return set of tuples which satisfy certain condition. I.e. we are counting how many tuples satisfy a condition. If we convert count to sum, and sum up 1's every time when the condition is met and 0's every time when the condition is not met, we will get the same result. I.e.

```
Count(Filter(set, condition)) = Sum(set, Iif(condition, 1, 0))
```

Using this formula we can rewrite our calculation as following:

```
WITH MEMBER [Measures].[High Volume Products Count] AS
 Sum(
   [Product].[Product].[Product],
   Iif([Measures].[Internet Order Quantity] > 5,1,0))
SELECT [Customer].[Customer Geography].[Country] ON 0
, [Date].[Calendar].[Date].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Measures].[High Volume Products Count]
```

Executing this query yields the following stats:

```
Time             : 6 sec 375 ms
Calc covers      : 4
Cells calculated : 6948
Sonar subcubes   : 1
SE queries       : 1
Cache hits       : 1
Cache misses     : 1
Cache inserts    : 1
Cache lookups    : 2
Memory Usage KB  : 0
```

This is definitely much better. The time is down to 6 seconds, and we can tell that within every cell the Sum works very efficiently, because we only see 6948 cell calculated (this is the exact number of cell in the resulting cellset). Yet, we are not in true block computation mode yet. We are still running Sum for every cell, instead of computing the entire query in one operation. What prevents us from doing it now ? Now the problem is with Iif function inside the Sum. I have written about [Iif function and its interaction with block mode](#performance-of-iif-function-in-mdx) in the past. If we reread that article, we will see that we are in the scenario where condition inside Iif looks at the cell values and not at the attribute coordinates, and the only thing we can do here is to have one of the branches to return NULL. And it probably makes sense to define our calculated member to return NULL instead of 0 when there are no products which satisfy our condition. After this rewrite we get

```
WITH MEMBER [Measures].[High Volume Products Count] AS
 Sum(
   [Product].[Product].[Product],
   Iif([Measures].[Internet Order Quantity] > 5,1,NULL))
SELECT [Customer].[Customer Geography].[Country] ON 0
, [Date].[Calendar].[Date].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Measures].[High Volume Products Count]
```

This gets us down to 4 seconds, which is yet another improvement, but still doesn't yet reach the best execution plan. Now it is time to use the performance optimization hints. Looking at the expression Iif([Measures].[Internet Order Quantity] > 5,1,NULL) we observe that it is guaranteed to be NULL when [Measures].[Internet Order Quantity] is NULL. Therefore we can define the MDX script flavor of NON_EMPTY_BEHAVIOR for it. Since NEB cannot be defined on subexpressions, we will separate it into special calculated measure. Let's write the following fragment inside MDX Script:

```
CREATE HIDDEN Summator;
[Measures].[Summator] = Iif([Measures].[Internet Order Quantity] > 5,1,NULL);
NON_EMPTY_BEHAVIOR([Measures].[Summator]) = [Measures].[Internet Order Quantity];
```

And then use it inside our calculation:

```
WITH
MEMBER [Measures].[High Volume Products Count] AS
 Sum([Product].[Product].[Product], [Measures].[Summator])
SELECT [Customer].[Customer Geography].[Country] ON 0
, [Date].[Calendar].[Date].MEMBERS ON 1
FROM [Adventure Works]
WHERE [Measures].[High Volume Products Count]
```

Finally, when we execute this query, it finishes in about 0.2 second (218 milliseconds). This is the performance we expect to observe from the block computation mode. From 32 seconds to 0.2 seconds - improvement of over 160 times !

Now the even better news are, that starting with Katmai November CTP5 (which was released couple of days ago, so I finally can publicly speak about it), the trick with explicitly defining NON_EMPTY_BEHAVIOR is not required, the engine recognizes it itself. Therefore, even our previous query (the one which took 4 seconds in AS2005) returns in 0.2 seconds in AS2008. (This improvement in query optimizer in Katmai is just a tiny little tip of the iceberg around improvements in block computation query plans, and I intend to cover this subject in more depth in the upcoming blogs, if I will have enough time for that).

---

## MDX and partitioning

_Published 2007-12-18 21:21 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2007/12/18/mdx-and-partitioning.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2007/12/18/mdx-and-partitioning.aspx))_

Partitions have been a built-in feature of Analysis Services ever since the first version. Naturally, all the engine subsystems, including the MDX query optimizer, work well with partitions. There are rare cases, however, when over-aggressive prefetching can generate query plan which is not optimal with respect to the partitioning scheme. Today we will review one such scenario and see how MDX could be rewritten to suit the partitioning scheme better.

Let's consider scenario where we need to determine the last date for which there is data in certain measure group. The example will be built around Adventure Works sample database, using Date dimension and Internet Sales Amount as a measure.

_One more thing to note: while writing this post I used MDX Studio which simplifies many operations, so when below I say "look at the set", it means inspecting it in the Watch window of MDX Studio, when I say "clear the cache", it means using MDX Studio's cache clear button etc. The only other tool that needs to be run is Profiler, since AS traces are not yet integrated into MDX Studio, but the MDX Studio development team is working on this feature. Also, in order to be able to run MDX Script statements from within MDX Studio, I added "Cube=Adventure Works" in the Connection Properties field of the Connect dialog._

**_Due to limitations of sqlblog.com, in all examples below remove the space before the square braket in the [Date ] fragments_**

The most straightforward way to compute the last date is by using the following formula:

```
CREATE SET CurrentCube.LastDate as Tail(NonEmpty([Date ].[Date ].[Date ], [Measures].[Internet Sales Amount]), 1)
```

We can see that the result set will have a single member in it - July 31, 2004. But if we execute this statement over the clean cache, we can see the following events in the trace:

```
Query Begin    0 - MDXQuery    MDX Studio v0.2.6.0
Progress Report Begin    14 - Query    Started reading data from the 'Internet_Sales_2001' partition.
Progress Report Begin    14 - Query    Started reading data from the 'Internet_Sales_2002' partition.
Progress Report Begin    14 - Query    Started reading data from the 'Internet_Sales_2003' partition.
Progress Report End    14 - Query    Finished reading data from the 'Internet_Sales_2001' partition.
Progress Report Begin    14 - Query    Started reading data from the 'Internet_Sales_2004' partition.
Progress Report End    14 - Query    Finished reading data from the 'Internet_Sales_2002' partition.
Progress Report End    14 - Query    Finished reading data from the 'Internet_Sales_2003' partition.
Progress Report End    14 - Query    Finished reading data from the 'Internet_Sales_2004' partition.
Query End    0 - MDXQuery
```

We see that all partitions got queried, even though the last non empty date is in 2004, and therefore it should've been enough to query just the Internet_Sales_2004 partition. Unfortunately, the query optimizer gets carried away in this example, decides to ignore the outer Tail(..., 1) and executes NonEmpty over all dates literally over all dates. So, we need a different strategy here. The second obvious strategy for finding last non empty date is the recursive approach - start from the last date in the dimension and move back by one date until we run into a date which has data. The formula for that is

```
CREATE
 MEMBER CurrentCube.LastDateIndex AS
   Iif(
    IsEmpty([Measures].[Internet Sales Amount]),
    [Date ].[Calendar].PrevMember,
    Rank([Date ].[Calendar].CurrentMember, [Date ].[Calendar].[Date ])
   )
 SET LastDate AS [Date ].[Calendar].[Date ].Item((LastDateIndex, Tail([Date ].[Calendar].[Date ],1).Item(0))-1)
```

Here we implemented the recursive logic inside calculated member LastDateIndex, and then we position it on the last date (using Tail(1) over level of dates for that). The result is the same as before, but trace looks very different:

```
Query Begin	0 - MDXQuery	MDX Studio v0.2.6.0
Query Subcube	2 - Non-cache data August 31, 2004
Query Subcube	2 - Non-cache data August 30, 2004
Query Subcube	2 - Non-cache data August 29, 2004
Query Subcube	2 - Non-cache data August 28, 2004
Query Subcube	2 - Non-cache data August 27, 2004
Query Subcube	2 - Non-cache data August 26, 2004
Query Subcube	2 - Non-cache data August 25, 2004
Query Subcube	2 - Non-cache data August 24, 2004
Query Subcube	2 - Non-cache data August 23, 2004
Query Subcube	2 - Non-cache data August 22, 2004
Query Subcube	2 - Non-cache data August 21, 2004
Query Subcube	2 - Non-cache data August 20, 2004
Query Subcube	2 - Non-cache data August 19, 2004
Query Subcube	2 - Non-cache data August 18, 2004
Query Subcube	2 - Non-cache data August 17, 2004
Query Subcube	2 - Non-cache data August 16, 2004
Query Subcube	2 - Non-cache data August 15, 2004
Query Subcube	2 - Non-cache data August 14, 2004
Query Subcube	2 - Non-cache data August 13, 2004
Query Subcube	2 - Non-cache data August 12, 2004
Query Subcube	2 - Non-cache data August 11, 2004
Query Subcube	2 - Non-cache data August 10, 2004
Query Subcube	2 - Non-cache data August 9, 2004
Query Subcube	2 - Non-cache data August 8, 2004
Query Subcube	2 - Non-cache data August 7, 2004
Query Subcube	2 - Non-cache data August 6, 2004
Query Subcube	2 - Non-cache data August 5, 2004
Query Subcube	2 - Non-cache data August 4, 2004
Query Subcube	2 - Non-cache data August 3, 2004
Query Subcube	2 - Non-cache data August 2, 2004
Query Subcube	2 - Non-cache data August 1, 2004
Progress Report Begin	14 - Query	Started reading data from the 'Internet_Sales_2004' partition.
Progress Report End	14 - Query	Finished reading data from the 'Internet_Sales_2004' partition.
Query Subcube	2 - Non-cache data July 31, 2004
Query End	0 - MDXQuery
```

Now we see lots of non-cached Query Subcube requests for the dates going from August 31, 2004 down to July 31, 2004. Interestingly, only the last one triggers reading of the partition, since for the others, partition autoslice automatically detects that they don't belong to any partition. So in certain sense this is a good result, since we only touched one partition, but in another sense, this query plan with lots of Query Subcube requests doesn't look good. We were lucky, that in Adventure Works there were only 31 days at the end of Date dimension without data, so recursion went 31 step only. But it is not uncommon to have Date dimensions looking several years ahead, in which case recursion could go on for thousands of steps, and overhead of thousands of Query Subcube requests could become substantial, not to mention the overhead of the depth of recursion.

This leads us to another approach. Instead of iterating by days, we can iterate by partitions. Since in Adventure Works partitioning scheme is by years, we will iterate by years, and then find the last non empty date within a year. The MDX that implements this approach is below:

```
CREATE
 MEMBER CurrentCube.LastYearIndex AS
  Iif(
   IsEmpty([Measures].[Internet Sales Amount]),
   [Date ].[Calendar Year].PrevMember,
   Rank([Date ].[Calendar Year].CurrentMember, [Date ].[Calendar Year].[Calendar Year])
  )
 SET LastYear AS [Date ].[Calendar Year].[Calendar Year].Item((LastYearIndex, [Date ].[Calendar Year].LastChild)-1)
 SET LastDate AS Tail(NonEmpty([Date ].[Date ].[Date ].MEMBERS, (LastYear, [Measures].[Internet Sales Amount])), 1)
```

Again, this gives us the desired result, and now the trace looks like following:

```
Query Begin	0 - MDXQuery	MDX Studio v0.2.6.0
Progress Report Begin	14 - Query	Started reading data from the 'Internet_Sales_2004' partition.
Progress Report End	14 - Query	Finished reading data from the 'Internet_Sales_2004' partition.
Query Subcube	2 - Non-cache data
00000000,000,00000,00,000000000000100000,000000000000000000,000000000000000000,0000000000000000000000,000000000000000000000,00,10
Progress Report Begin	14 - Query	Started reading data from the 'Internet_Sales_2004' partition.
Progress Report End	14 - Query	Finished reading data from the 'Internet_Sales_2004' partition.
Query Subcube	2 - Non-cache data
00000000,000,00000,00,010000000000100000,000000000000000000,000000000000000000,0000000000000000000000,000000000000000000000,00,10
Query End	0 - MDXQuery
```

We eliminated lots of Query Subcube requests, but we still have two, and now each one triggers query of partition. Why there are two of them ? This is easily answered by inspecting the Query Subcube granularity bitmasks. We see that the difference between them is in the Date dimension. First Query Subcube doesn't have granularity on Date attribute, while the second one has. It is clear now, that the first Query Subcube request is triggered by IsEmpty([Measures].[Internet Sales Amount]) check inside Iif - because it happens at the Year granularity, and the second Query Subcube is due to NonEmpty over dates with the filter on the specific year.

We don't like the fact that we go to the partition twice, essentially for the same data but on different granularity. So we can do a little trick in MDX. Since we will have to go to the Date granularity within a year anyway, let's do it sooner rather than later - and expand granularity already inside Iif check. The resulting MDX will look like following:

```
CREATE
 MEMBER CurrentCube.LastYearIndex AS
  Iif(
   IsEmpty(Aggregate(Descendants([Date ].[Calendar], [Date ].[Calendar].[Date ]), [Measures].[Internet Sales Amount])),
   [Date ].[Calendar Year].PrevMember,
   Rank([Date ].[Calendar Year].CurrentMember, [Date ].[Calendar Year].[Calendar Year])
  )
 SET LastYear AS [Date ].[Calendar Year].[Calendar Year].Item((LastYearIndex, [Date ].[Calendar Year].LastChild)-1)
 SET LastDate AS Tail(NonEmpty([Date ].[Date ].[Date ].MEMBERS, (LastYear, [Measures].[Internet Sales Amount])), 1)
```

Let's see what we get in the trace now:

```
Query Begin	0 - MDXQuery	MDX Studio v0.2.6.0
Progress Report Begin	14 - Query	Started reading data from the 'Internet_Sales_2004' partition.
Progress Report End	14 - Query	Finished reading data from the 'Internet_Sales_2004' partition.
Query Subcube	2 - Non-cache data
00000000,000,00000,00,011010000001100000,000000000000000000,000000000000000000,0000000000000000000000,000000000000000000000,00,10
Query Subcube	1 - Cache data
00000000,000,00000,00,010000000000100000,000000000000000000,000000000000000000,0000000000000000000000,000000000000000000000,00,10
Query End	0 - MDXQuery
```

This is perfect - exactly what we wanted. The second Query Subcube which used to be Non-cache data, now turned into cached one, and there is only one query to only one partition going on.

_This post was written as a result of_ [_discussion_](http://www.sql.ru/forum/actualthread.aspx?tid=506477) _on sql.ru forum_

---

## Take advantage of FE caching to optimize MDX performance

_Published 2008-03-28 17:46_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/03/28/take-advantage-of-fe-caching-to-optimize-mdx-performance.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/03/28/take-advantage-of-fe-caching-to-optimize-mdx-performance.aspx))_

We usually treat caching system of Analysis Services as a black box, trusting that it will do the "right thing" to optimize the execution. And this is how things should be in the ideal world, caching system should be completely transparent to the end user. However, even though MDX query optimizer and caching system are very sophisticated, they are not perfect. In this article we will see how with very simple MDX rewrites, we can take better advantage of caching, and increase performance of MDX calculations significantly.

[Image: image](http://upload.wikimedia.org/wikipedia/commons/thumb/8/8c/Standard_deviation_diagram.svg/350px-Standard_deviation_diagram.svg.png)(In order to follow examples in this article, you will need to use MDX Studio tool)

As an example we will use very simple statistical analysis of the data, where we would apply "[Three sigma rule](http://en.wikipedia.org/wiki/68-95-99.7_rule)" to find outliers across combination of attributes. It is based on the fact that for data which conforms [normal distribution](http://en.wikipedia.org/wiki/Normal_distribution) almost all of the values (99.7% of them) will lay within 3 standard deviations of the mean. So the values which are farther from the mean by more than 3 standard deviations can be considered outliers. (There are of course more advanced methods to find outliers in the data, but for the purpose of this article this is representative enough).

We will start with the analysis of Internet Sales by day inside Adventure Works cube. The MDX to find out "farther than three sigma" days seems straightforward

```
with
 member sales_avg   as Avg  ([Date].[Date].[Date], [Internet Sales Amount]), format_string = 'currency'
 member sales_stdev as StDev([Date].[Date].[Date], [Internet Sales Amount]), format_string = 'currency'
select { [Internet Sales Amount] } on 0
, filter([Date].[Date].[Date], abs([Internet Sales Amount]-sales_avg) > 3*sales_stdev) on 1
from [Adventure Works]
```

If we execute this query we will get the list of 10 outlier dates. But the query takes 7.5 seconds to execute. This is horrible ! 7.5 seconds to go through 1158 members seem completely unreasonable. To get a better idea about what's going on, let's take a look at some execution statistics collected by MDX Studio:

```
Time             : 7 sec 417 ms
Calc covers      : 1164
Cells calculated : 1344448
Sonar subcubes   : 3
SE queries       : 1159
Cache hits       : 1159
Cache misses     : 2
Cache inserts    : 2
Cache lookups    : 1161
```

Now we can understand what was going on here. For each one of these 1158 members, the engine recalculated both average and standard deviation, even though they were exactly the same at each point (it is easy to verify through debugger in MDX Studio). The problem is that the engine didn't figure out itself that average and standard deviation were the same for all dates, so we need to help it a little bit. We can redefine sales_avg as a calculation which goes up to All member in Date attribute. This way regardless at which date we are looking right now, the cell coordinate will shift to the All member, and will be computed only once, because all the other times it is referenced it can be answered from FE cache. Calculation rewritten with this trick in mind will look the following:

```
with
 member sales_avg_   as Avg  ([Date].[Date].[Date], [Internet Sales Amount]), format_string = 'currency'
 member sales_stdev_ as StDev([Date].[Date].[Date], [Internet Sales Amount]), format_string = 'currency'
 member sales_avg as ([Date].[Date].[All Periods],sales_avg_), format_string = 'currency'
 member sales_stdev as ([Date].[Date].[All Periods],sales_stdev_), format_string = 'currency'
select { [Internet Sales Amount] } on 0
, filter([Date].[Date].[Date], abs([Internet Sales Amount]-sales_avg) > 3*sales_stdev) on 1
from [Adventure Works]
```

If we execute it now, it is done in mere 0.1 fraction of second. The MDX Studio stats look like following

```
Time             : 109 ms
Calc covers      : 9
Cells calculated : 4642
Sonar subcubes   : 3
SE queries       : 2
Cache hits       : 4
Cache misses     : 2
Cache inserts    : 2
Cache lookups    : 6
```

This is much better. Instead of SE query per cell, we got only 2 SE queries (one for axis and one for avg/stdev calculation). There are also significantly less cells calculated, since both average and standard deviation are calculated only once now and served from the cache.

Let's make the problem a little bit complex now. We computed statistics across all 4 years, and discovered that all the outlier dates were in 2004. This is probably attributed to the growth over time. So let's compute statistics differently now, instead of computing them for all dates in 4 years, let's compute them within each month, and find outliers within the month. The straightforward approach to this can be coded in MDX as following.

```
with
 member sales_avg   as Avg  ([Date].[Calendar].Parent.children, [Internet Sales Amount]), format_string = 'currency'
 member sales_stdev as StDev([Date].[Calendar].Parent.children, [Internet Sales Amount]), format_string = 'currency'
select { [Internet Sales Amount], sales_avg, sales_stdev } on 0
, filter([Date].[Date].[Date], abs([Internet Sales Amount]-sales_avg) > 3*sales_stdev) on 1
from [Adventure Works]
```

Executing this query now finds two outliers:

|  | Internet Sales Amount | sales_avg | sales_stdev |
|---|---|---|---|
| July 22, 2001 | $38,241.29 | $15,270.59 | $6,747.86 |
| December 8, 2001 | $55,454.04 | $24,371.87 | $10,146.40 |

And the MDX Studio stats will be

```
Time             : 704 ms
Calc covers      : 1206
Cells calculated : 38792
Sonar subcubes   : 41
SE queries       : 1198
Cache hits       : 1198
Cache misses     : 2
Cache inserts    : 2
Cache lookups    : 1200
```

Again, the stats don't look good. Too many SE queries, too many cells calculated. How can we apply the same technique as before ? Moving coordinate to the All dates will be incorrect now, because average and standard deviations are now different for every month. Therefore we need to move coordinates to the month level. The most natural way of doing it is simple move call to the Parent function from within the Avg/Stdev calls into the tuple coordinate shift transformation. Here is how the resulting query will look like:

```
with
 member sales_avg_   as Avg  ([Date].[Calendar].children, [Internet Sales Amount]), format_string = 'currency'
 member sales_stdev_ as StDev([Date].[Calendar].children, [Internet Sales Amount]), format_string = 'currency'
 member sales_avg    as ([Date].[Calendar].Parent,sales_avg_), format_string = 'currency'
 member sales_stdev  as ([Date].[Calendar].Parent,sales_stdev_), format_string = 'currency'
select { [Internet Sales Amount], sales_avg, sales_stdev } on 0
, filter([Date].[Date].[Date], abs([Internet Sales Amount]-sales_avg) > 3*sales_stdev) on 1
from [Adventure Works]
```

The stats from this rewrite will be

```
Time             : 203 ms
Calc covers      : 162
Cells calculated : 6954
Sonar subcubes   : 117
SE queries       : 78
Cache hits       : 78
Cache misses     : 2
Cache inserts    : 2
Cache lookups    : 80
```

Which is much more reasonable result.

---

## Subselects, SCOPEs and hierarchy navigation MDX functions

_Published 2008-04-01 00:24_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/04/01/subselects-scopes-and-hierarchy-navigation-mdx-functions.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/04/01/subselects-scopes-and-hierarchy-navigation-mdx-functions.aspx))_

_\*\*\*\*\* This post was intended as an April Fools joke. Sorry about all the people who took it seriously \*\*\*\*\*_

One of the hardest things that Analysis Services users are facing is interaction of different features. Subselects and CREATE SUBCUBE statements can work fine by themselves, MDX Scripts containing SCOPE and assignment statements also work fine by themselves. MDX hierarchy navigation functions such as Children, Parent, Lag etc work fine by themselves too. But what happens when you put all of them together. The result could be quite unpredictable. In this article we will review such scenarios, and recommend solution which provides best performance.

Let's consider the following MDX query from the Adventure Works cube:

```
select Measures.Amount on 0
, Exists([Date].[Date].members,[Date].[Month of Year].[All Periods].Children.Item(3)) on 1
from (select [Date].[Day of Month].&[13].Lag(12) on 0 from [Adventure Works])
```

By virtue of placing Measures.Amount on the axis, this query goes against Financial Reporting measure group, which has quite a few calculations in it. The query also features simple subselect and few MDX navigation functions such as Children and Lag. There doesn't seem anything alarming in this combination, yet when we run this query it takes 12 second to execute it ! Let's make a simple change to switch from mixed granularities on Date to single granularity by replacing [Date].[Date].members with [Date].[Date].[Date].members as following:

```
select Measures.Amount on 0
, Exists([Date].[Date].[Date].members,[Date].[Month of Year].[All Periods].Children.Item(3)) on 1
from (select [Date].[Day of Month].&[13].Lag(12) on 0 from [Adventure Works])
```

Now the execution is almost instantaneous. So what is going on here ? Let's investigate by running the first query in [MDX Studio](http://sqlblog.com/controlpanel/blogs/www.mosha.com/msolap/mdxstudio.htm). We will get the following stats out of it:

```
Time             : 12350 ms
Calc covers      : 2396
Cells calculated : 2168562
Sonar subcubes   : 7678
SE queries       : 15312
```

It is immediately clear from looking at these stats what went wrong here. The hierarchy navigation MDX functions usually interact normally with calculations inside MDX script, since they simply change cell coordinates. However, since the original query had mixed granularity (i.e. both All member and individual dates), the subselect forces visual totals mode to be applied to the All member. This triggers recalculation of the partial aggregates, and as a result MDX script calculations applied not once, but hundreds of times (depending on how many members are there in the hierarchy by which navigation functions operate).

This is a serious problem, and there is really no easy solution for it. Best advice would be to rewrite MDX to avoid the combination of the following three features:

1\. Subselects with visual totals

2\. MDX Script statements such as SCOPE, assignment and also custom member formulas

3\. Hierarchy navigation MDX functions

However it is often impossible to avoid such combinations. If this is your case, the only known solution is to tweak some server property. The property name is Query\\PartialAggregationMode. By default it is set to 0, but it needs to be changed to 9, and then server needs to be restarted. Now running the first query, we observe that it finishes in mere 125 ms. Please note, that there could be some side effects from changing this property if the cube has materialized referenced dimension or many to many dimension. More information about this property and all of its effects in this [KB article](http://en.wikipedia.org/wiki/April_Fools%27_Day).

---

## MDX answer to NextAnalytics challenge

_Published 2008-06-08 18:05 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/08/mdx-answer-to-nextanalytics-challenge.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/08/mdx-answer-to-nextanalytics-challenge.aspx))_

[NextAnalytics](http://www.nextanalytics.com/) is a young BI company founded by Ward Yaternick of OLAP@Work fame. He has a blog dedicated to his new product, and while I was reading it, I ran across the post named “[Can a business intelligence product be used to answer analytic questions?](http://www.nextanalytics.com/MyBlog/MyBlog/Can-a-business-intelligence-product-be-used-to-answer-analytic-questions.html)”. The main premises of this post was that real-life non-trivial calculations are very difficult with traditional BI tools using SQL or MDX, but can be done in much simpler fashion using NextAnalytics product. Ward then gives very concrete example:

> _That’s the crux of the problem: The nature of analytics often means that the need evolves. It’s either because the analytics identified the problem or the analytic led to other questions. By their nature, analytics are iterative and sequential. For example:_
>
> - _I want to see the fastest growing products but it's more complicated than just telling me one measurement._
> - _for each region, I want to see which products were growing faster than the rolling six month average, at least six times out of the last N periods._
> - _next, again for each region, of those products that were just discovered, which ones grew by more than twenty five percent from the start of the period to the end of the period._
> - _I want to know the intersection of those two sets of products across all regions._
> - _By the way, I won’t need these questions answered until next year at this time, although I might change them a bit._

Certainly this looks like something that can be done with basic MDX. Ward, however, stated that

> _That’s an example of one analytic combined with another, iteratively and sequentially. Neither of which would be possible in MDX or SQL without the creation of a complex underlying data structure. Notice that this isn’t simply an OLAP “drill down” or a “slice and dice”. These are distinct questions, with the answers needing to be merged and intersected. This kind of query would take only a few hours in nextanalytics, or a few months in a BI tool._

I left a comment to the blog saying that I disagreed with Ward’s statement, and unless by “complex underlying data structure” he meant regular OLAP cube, I thought this example can be easily done in MDX. Ward took his time to reply to my comment, going into detail how this would be done with nextanalytics:

> _Allow me to describe the processing a bit better in a pseudocode style:  
> // the column axis has time periods, the row axis has regions and products.  
> for each region  
> {  
> // part 1  
> calculate the rolling six month average  
> calcualte the growth of that  
> count each "growth" calc to the row average  
> keep only rows above average six or more times  
> // part 2  
> remove all time periods except the first and last  
> calculate growth  
> remove any below 25 %  
> // part 3  
> intersect part 1 and part 2  
> }_

And then he threw a gauntlet, challenging me to do the same in MDX as easily as the pseudocode above.

> _Note that in part 1, the output of the rolling average becomes the input to the growth calculations.  
> Now that I've been more clear, do you still think this is achievable in MDX? Is it fair of me to qualify your claim by saying "In a single MDX expression?" "someone with a normal amount of MDX education" and "not having to create intermediate data structures in a server or disk"? Because, if it takes any of that, then my blog's point still stands IMO.  
> To do all that with nextanalytics is about just as many lines as what I just typed above. No external tables, no external cubes. And, the nextanalytics "code" is still readable a year later and easily modified._

Well, I decided to pick up this challenge, and write complete implementation of this problem in MDX using Adventure Works sample database. I also decided to time myself to see how much time it will actually take – to have real answer to the claim that it would take “_few months in a BI tool_”. This weekend it was mix of rain and clouds in Seattle, so my family didn’t go backpacking, and I thought that I would use 2 hour window between teaching my son to bike on two wheels and going to watch “[Chronicles of Narnia: Prince Caspian](http://www.imdb.com/title/tt0499448/)”, to implement this. This blog presents the results of this experiment.

I used [MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm) to develop all of the code. One nice thing about it, is that it allows mixing MDX Script type of statement, which I used to define calculated measures with SELECT statements. In order to do it, I just specified “Cube=Adventure Works” in the connection string, and everything worked fine. (Of course, I also could’ve used more traditional syntax of CREATE MEMBER statement, but I am too used to MDX Scripts now).

I went line by line over the Ward’s pseudocode writing MDX for it. I didn’t try to write the super-optimized MDX, and I didn’t do any smart tricks – I just wanted to write natural, most straightforward MDX, that average MDX developer would’ve done in my place.

_calculate the rolling six month average_

There are several techniques how to approach it, and I wrote both chapter in my “Fast Track to MDX” book and blog entry about it, but let’s take the simplest approach:

```
// calculate the rolling six month average
CREATE Rolling6MonthAverage;
(Rolling6MonthAverage, [Date].[Month Name].[Month Name])
  = Avg([Date].[Month Name].Lag(5):[Date].[Month Name], [Measures].[Internet Sales Amount]);
```

This leaves the calculated measure to be NULL at the attributes above (or unrelated to) Month, and computes rolling 6 month average for Month and all attributes to which Month is related (i.e. Day etc).

_calcualte the growth of that_

That’s the part where Ward made a comment of “_Note that in part 1, the output of the rolling average becomes the input to the growth calculations_”. I just wanted to note, that this is absolutely routine in MDX

```
// calcualte the growth of that
CREATE GrowthOfRolling6MonthAverage = Rolling6MonthAverage - (Rolling6MonthAverage, [Date].[Month Name].PrevMember);
```

_count each "growth" calc to the row average_

The way I interpret this is we need to compare sales growth to the growth of rolling average and then count how many times sales growth exceeded growth of rolling average. For simplicity of reading, I broke this into two calculated measures, one computing sales growth, and another one doing counting. Of course, it could’ve been done in one calculated measure too, but this way it is a little more natural to read.

```
// calculate growth
CREATE GrowthOfSales = [Measures].[Internet Sales Amount] - ([Measures].[Internet Sales Amount], [Date].[Month Name].PrevMember);
```

In the original posting, Ward said “for each region, I want to see which products were growing faster than the rolling six month average, at least six times out of the last N periods.” So I really had choose what N periods would be in my example – and I choose that we are interested in the months of 2003.

```
// count each "growth" calc to the row average
CREATE HowManyTimeGrowthExceededRollingAverage =
  Count(
    Filter(([Date].[Calendar Year].&[2003],[Date].[Month Name].[Month Name]), GrowthOfSales > GrowthOfRolling6MonthAverage));
```

_keep only rows above average six or more times_

This is simple filter, but since we need to find products for every region, we also need to run Generate over regions. For Adventure Works, I choose Country attribute to represent regions:

```
// keep only rows above average six or more times
CREATE SET ProductsThatGrewFasterThanRollingAverageMore6OrMoreTimes AS
 Generate([Customer].[Customer Geography].[Country],
    CrossJoin([Customer].[Customer Geography],
      Filter(
        [Product].[Product].[Product],
        HowManyTimeGrowthExceededRollingAverage >= 6
      )
    )
  );
```

My understanding of nextanalytics scripting language is that it computes static sets in certain context, and this is why I used CREATE SET statement in MDX. However, MDX is obviously capable of computing such a set completely dynamically, depending on the current context, slices, subcubes etc.

_remove all time periods except the first and last  
calculate growth_

Aha, here we have an opportunity to replace two lines of nextanalytics script with just one line of MDX. We don’t need to remove anything to calculate growth from the start of period to its end. Assuming again that the period is months in 2003, we would just use OpeningPeriod and ClosingPeriod MDX functions.

```
// create growth from start to end of period
CREATE GrowthFromStartToEnd =
  ([Measures].[Internet Sales Amount], ClosingPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]))
- ([Measures].[Internet Sales Amount], OpeningPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]));
```

_remove any below 25 %_

One way to do it is to create calculated measure which computes relative growth as percentage, but then we would need to deal with division by zero handling, so it is simpler to code the 25% rule inside the Filter itself.

```
CREATE SET ProductsThatGrewMoreThan25PctFromStartToEnd AS
  Generate([Customer].[Customer Geography].[Country],
    CrossJoin([Customer].[Customer Geography],
      Filter([Product].[Product].[Product],
        GrowthFromStartToEnd >
           0.25*([Measures].[Internet Sales Amount],
             OpeningPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]))
      )
    )
  );
```

_intersect part 1 and part 2_

Just to prove the point, let’s use Intersect function. However, better approach would’ve been to use the Generate(Filter()), and combine the conditions inside Filter using AND. The following query shows final set of products by regions:

```
SELECT {} ON 0
, Intersect(
    ProductsThatGrewFasterThanRollingAverageMore6OrMoreTimes,
    ProductsThatGrewMoreThan25PctFromStartToEnd ) ON 1
FROM [Adventure Works]
```

Hopefully this exercise will convince Ward that MDX is pretty powerful, yet simple language which allows for complex analysis. But how long did it take to implement all this logic. I measured myself, and it only took 21 minutes of my time to write all of the MDX statements. However, this also included about 4 minutes to arbitrage dispute between my kids, so net spent time was 17 minutes. Factoring that I am probably faster at writing MDX than average, I estimate that it would take around 1 hour to somebody with “_normal amount of MDX education”_. Much better than “_few months in BI tool”_ and also somewhat better than “_few hours in nextanalytics”._

---

## Follow up on NextAnalytics challenge

_Published 2008-06-10 23:28_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/10/follow-up-on-nextanalytics-challenge.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/10/follow-up-on-nextanalytics-challenge.aspx))_

My post “[MDX answer to NextAnalytics challenge](#mdx-answer-to-nextanalytics-challenge)” triggered some very active discussion, and I would like to address some of the comments

> [_Chris Webb_](http://cwebbbi.spaces.live.com/) _said:  
> I've done a fair amount of teaching MDX and the truth is that people do find even the basics very difficult to understand, but my feeling is that the problem people have with MDX is not the language as such but thinking a) multidimensionally and b) in sets. The question is then, does Ward's new language solve either of these problems? Or has he reinvented the wheel?_

I agree with the a) part, but not with the b) part. Thinking multidimensional is hard and take some time to get used to. However thinking in sets is not hard at all. SQL language is mostly based on relational algebra and uses sets extensively. Practitioners don’t find sets difficult.

> [_Thomas Ivarsson_](http://thomasianalytics.spaces.live.com/) _said:  
> Can you publish the entire script at the end of this blog post? My conclusion is that we need better clients that can create these analytics sets at run time. End users will never do this and it is impossible to create all sets that the business users would like to have. It will fill up a cube in no time._

I am pessimistic that we will ever see such sophisticated clients. If they were in demand, we would’ve already had them. I am afraid the users will have to code such analytics either using MDX or NextAnalytics script or something else. End users don’t have any problem building such sets in Excel, so maybe Excel is our hope ?

Here is the entire script:

```
// Nextanalytics challenge

// calculate the rolling six month average
CREATE Rolling6MonthAverage;
(Rolling6MonthAverage, [Date].[Month Name].[Month Name])
  = Avg([Date].[Month Name].Lag(5):[Date].[Month Name], [Measures].[Internet Sales Amount]);

// calcualte the growth of that
CREATE GrowthOfRolling6MonthAverage = Rolling6MonthAverage - (Rolling6MonthAverage, [Date].[Month Name].PrevMember);

// calculate growth
CREATE GrowthOfSales = [Measures].[Internet Sales Amount] - ([Measures].[Internet Sales Amount], [Date].[Month Name].PrevMember);

// count each "growth" calc to the row average
CREATE HowManyTimeGrowthExceededRollingAverage =
  Count(
    Filter(([Date].[Calendar Year].&[2003],[Date].[Month Name].[Month Name]), GrowthOfSales > GrowthOfRolling6MonthAverage));

CREATE SET ProductsThatGrewFasterThanRollingAverageMore6OrMoreTimes AS
 Generate([Customer].[Customer Geography].[Country],
    CrossJoin([Customer].[Customer Geography],
      Filter(
        [Product].[Product].[Product],
        HowManyTimeGrowthExceededRollingAverage >= 6
      )
    )
  );

SELECT {} ON 0
, ProductsThatGrewFasterThanRollingAverageMore6OrMoreTimes ON 1
FROM [Adventure Works]

// create growth from start to end of period
CREATE GrowthFromStartToEnd =
  ([Measures].[Internet Sales Amount], ClosingPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]))
- ([Measures].[Internet Sales Amount], OpeningPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]));

CREATE SET ProductsThatGrewMoreThan25PctFromStartToEnd AS
  Generate([Customer].[Customer Geography].[Country],
    CrossJoin([Customer].[Customer Geography],
      Filter([Product].[Product].[Product],
        GrowthFromStartToEnd > 0.25*([Measures].[Internet Sales Amount], OpeningPeriod([Date].[Calendar].[Month], [Date].[Calendar].[Calendar Year].&[2002]))
      )
    )
  );

SELECT {} ON 0
, ProductsThatGrewMoreThan25PctFromStartToEnd ON 1
FROM [Adventure Works]

SELECT {} ON 0
, Intersect(
    ProductsThatGrewFasterThanRollingAverageMore6OrMoreTimes,
    ProductsThatGrewMoreThan25PctFromStartToEnd ) ON 1
FROM [Adventure Works]
```

> _[Miky Schreiber](http://miky-schreiber.com/Blog/) said:  
> I agree with Thomas. The question is how difficult it is to the end user. While the regular end user will never write MDX or NextAnalytics script, the advanced user will. Now, the question is what will be more simple for him - MDX or NextAnalytics script._

Valid point. But I don’t think there is an absolute measure of “what is simpler” – practitioners will tend to use the tool that they are more familiar with. MDX is probably more popular than nextanalytics, but SQL is way more popular than either one of these. And Excel will easily rival SQL in familiarity. On the other hand, developers will want to use “real” programming language. And the question of “what is simpler” will raise there as well. While functional languages like F# are clearly more suited for such tasks, more people are familiar with conventional languages like C#.

**Update:** Ward published the entire nextanalytics script for this problem, so constrast and compare it yourself: [http://www.nextanalytics.com/public/Examples/MDX-Challenge.html](http://www.nextanalytics.com/public/Examples/MDX-Challenge.html)

And finally Ward wrote long comment, from which I will cite selectively

> _[Ward Yaternick](http://nextanalytics.com/) said:_

> _I also don’t agree with your implicit assumption that the cube and other infrastructure parts are insignificant. To put a cube together from scratch and maintain it is a big decision and cost._
>
> …
>
> _Therefore, I think you have conclusively proved that (1) if the cube exists and (2) someone can author MDX then MDX does deliver on complex analytics._

I do agree with that. I wasn’t trying to say that setting up a cube was trivial. However, if the cube was set up for some particular purpose, it is very easy to extend it with MDX calculations to get additional value out of it.

> _nextanalytics can help in these situations because the data can come directly from SQL or CSV files and the incremental IT overhead behind an analytic is very low. You can feasibly write an analytic like what you did with MDX, run it against a CSV file or a simple SQL query, and then throw it away or keep it (all contained as lines in single text file) in a folder somewhere._

This certainly looks like a more agile way of doing things – quickly throw small script together, run it and move on. I think this approach will be attractive to lots of users – from small IT shops to independent users in bigger organizations. This is at odds, however, with classic methodology of building centralized data warehouse, one version of truth and all that. It doesn’t make it less viable, of course, it is just a tradeoff that someone will have to make – tradeoff between chaos and control, or, in Eric Raymond’s words, between bazaar and cathedral.

> _Another situation in which a cube isn’t ideal are when ISVs and consultants want to integrate analytics into their applications but they need to minimize the number of other vendor’s licenses and reduce the complexity and cost of the installed products. This priority is the same when an IT budget is under constraint._

I think this is somewhat weak argument, because it implies that both complexity and pricing of NextAnalytics is below this of other products, like Microsoft Analysis Services. But this is definitely something that practitioners will need to evaluate and compare.

> _Sometimes, the analytic data processing needs to run on a unix box against something like MySQL or Oracle i.e. where Microsoft OLAP isn’t available_

Just wanted to note, that even though data could be in Unix box, in Oracle or MySQL, Microsoft OLAP doesn’t have problem connecting to it. Oracle is fully supported data source, and many people were successful reading data from MySQL too.

> _Perhaps they need an Open Source client to make integration easier with their dashboard or portal. For this reason, they can’t use any of the popular OLAP Clients_

I didn’t quite get this. There are plenty of Open Source clients which connect just fine to Microsoft Analysis Services (usually through XMLA, but not only). Since you mentioned Pentaho earlier, I wanted to note that Pentaho Analysis Views are based on JPivot, which works fine with Microsoft OLAP. There are many other open source clients for Microsoft OLAP as well.

> _All this lands us where nextanalytics services it’s niches. By now I hope you can see our positioning. We’re not competing with MDX especially in the conditions you wrote about._

Yes, I think I see the positioning, and I believe that both your product and your approach have good potential, regardless of what MDX can and cannot do. And I actually think that it does compete, not just with MDX, but with OLAP and with Data Warehousing in general. And this is a good thing. Competition is healthy, it will force everybody to improve their products.

**Update:** Nextanalytics replied at [http://www.nextanalytics.com/public/Examples/MDX-Challenge.html](http://www.nextanalytics.com/public/Examples/MDX-Challenge.html)

---

## BI Survey 8

_Published 2008-06-13 23:28_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/13/bi-survey-8.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/13/bi-survey-8.aspx))_

BI Survey 8 is up and ready to accept participants. It’s hard to believe that we are at version 8 of what started as OLAP Survey 1 back in 2000. (On the other hand, my daughter also recently turned 8, she was born in 2000 too, and I still cannot believe that she is so big now, just finished second grade, it seems only yesterday she was a little baby). Anyway, over these years the OLAP/BI Survey has grown and matured, and every year many people including myself await the results and then carefully study them. So I encourage everybody to fill it, whether you use Microsoft OLAP, or some other OLAP system, whether you are happy or dissatisfied with it. More inputs – the better. Below is the official invitation from Nigel and Co:

> We would very much welcome your participation in The BI Survey, conducted annually by Nigel Pendse. This is the largest independent survey of business intelligence/OLAP users worldwide*.* The Survey will obtain input from a large number of organizations to better understand their buying decisions, the implementation cycle and the business success achieved. Both business and technical users, as well as vendors and consultants, are welcome.
>
> The BI Survey is strictly independent. While Microsoft and other vendors assist by inviting users to participate in the Survey, the vendors do not sponsor the survey, nor influence the questionnaire design or survey results. You will be able to answer questions on your usage of a BI product from any vendor. Your data will only be used anonymously, and no personal details will be passed to vendors or other third parties.
>
> As a participant, you will not only have the opportunity to ensure your experiences are included in the analyses, but you will also receive a summary of the results from the full survey. You will also have a chance of winning one of ten $50 Amazon vouchers. Click here to complete the survey on-line.
>
> English version: [http://www.eu-survey.com/BI_8/BI.asp?lan=1&lin=22](http://www.eu-survey.com/BI_8/BI.asp?lan=1&lin=22)
>
> German version: [http://www.eu-survey.com/BI_8/BI.asp?lan=2&lin=120](http://www.eu-survey.com/BI_8/BI.asp?lan=2&lin=120)
>
> Spanish version: [http://www.eu-survey.com/BI_8/BI.asp?lan=3&lin=213](http://www.eu-survey.com/BI_8/BI.asp?lan=3&lin=213)

---

## Counting distinct values in MDX

_Published 2008-06-14 18:13 · Tags: mdx, stored procedure_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/14/counting-distinct-values-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/14/counting-distinct-values-in-mdx.aspx))_

How many elements in the set have distinct values ? This sounds like a simple question. Apparently, this is well known problem in Excel, and there is a classic solution for it. There are plenty of sites in Internet (for example [here](http://www.mrexcel.com/archive/Formulas/18882.html) and [here](http://www.j-walk.com/ss/excel/usertips/tip061.htm)) which give the following solution:

```
=SUM(1/COUNTIF(A1:A6,A1:A6)))
```

(note that this formula needs to be entered with Ctrl-Shift-Enter to indicate that this is array formula, or it won’t give right result – one of the Excel quirks)

When someone showed me this solution, I just stared at it and I couldn’t understand how it worked. Only rewriting it in MDX clarified what was going on. Let’s take the following example based on Adventure Works – we want to count how different letters the product names start from (just wanted to pick something for which Product dimension didn’t have dedicated attribute, because otherwise it would’ve been too simple). The MDX which performs the same algorithm as Excel formula above in these conditions will look like following:

```
with
  member measures.CountDistinctLetters as
   Sum([Product].[Product].[Product].MEMBERS AS AllProducts,
       1/Filter([Product].[Product].[Product].MEMBERS,
          VBA!Left(AllProducts.Current.Name,1) = VBA!Left([Product].[Product].CurrentMember.Name,1)
         ).Count)

select CountDistinctLetters on 0
from [Adventure Works]
```

It is more verbose, but probably it is not simpler to understand to normal developer than the Excel’s formula. In the nutshell the idea is following: For every element in the set, we compute how many other elements produce the same value (this is COUNTIF in Excel, and Filter(…).Count in MDX), and then dividing 1 by this number we get fraction of current element. The summing up all these fractions will give the desired number.

(Unfortunately there is no easy way to debug such formulas. The MDX debugger inside [MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm) is not capable of dealing with such expressions. I actually spent quite a time thinking about how to build decent environment for debugging MDX, and after few failed starts I had what I consider as breakthrough idea. Early experiments were very encouraging, and if this idea works, I will blog soon about it. It radically different from all other MDX debugging attempts.)

It is clear that performance of such solution is horrible. For every element in the set, we go again and again over all elements in the set just to find out how many of them have same value. The algorithmic complexity of this nested loop approach is _O(n^2)_. Indeed the query above executes for 12 seconds. It is possible to slightly improve it, by forcing caching the results of VBA!Left through

```
with
  member Prefix as VBA!Left([Product].[Product].CurrentMember.Name,1)
  member measures.CountDistinctLetters as
   Sum([Product].[Product].[Product].MEMBERS AS AllProducts,
       1/Filter([Product].[Product].[Product].MEMBERS,
          (AllProducts.Current,Prefix) = Prefix
         ).Count)

select CountDistinctLetters on 0
from [Adventure Works]
```

and reducing time to 11 seconds, but obviously, different, more sane approach is needed here.

Another idea is instead of doing nested-loop algorithm, sort the elements of the set, and then scan sorted set once counting number of different elements. The only technical difficulty with that would be - while scaning sorted set, we need to compare current element with the previous one. Getting current element is easy, but how to get previous one ? There is no "Previous" function in MDX, there is only PrevMember, but it works on hierarchical ordering of the level, and here we have arbitrary set sorted by arbitrary criteria. The solution is to use CurrentOrdinal function, which returns the index of the tuple being iterated in the set, and then using CurrentOrdinal-1 as a new index, send it to Item function. In MDX this would be recorded as

```
with
  member Prefix as VBA!Left([Product].[Product].CurrentMember.Name,1)
  set ProductsSortedByPrefix as order([Product].[Product].[Product].MEMBERS, Prefix, BASC)
  member measures.CountDistinctLetters  as Sum(ProductsSortedByPrefix as y,
    iif(y.CurrentOrdinal = 1 OR Prefix <> (Prefix, y.Item(y.CurrentOrdinal-2)), 1, 0))

select CountDistinctLetters  on 0
from [Adventure Works]
```

This query executes much faster now, in only 0.234 seconds. The algorithmic complexity is down to _O(n\*log(n))_. However, it is still not perfect solution, since it is possible to solve this in just one scan of the original set, i.e. with _O(n)_ complexity. In order to do that, we will have to write stored procedure though.

```
public int CountDistinctValues(Set set, Expression exp)
{
    System.Collections.Hashtable ht = new System.Collections.Hashtable();
    foreach (Tuple t in set.Tuples)
    {
        string v = exp.Calculate(t).ToString();
        if ( !ht.ContainsKey(v) )
            ht.Add(v, null);
    }

    return ht.Count;
}
```

Now, if we use this stored procedure in the query as following

```
with member CountDistinctLetters as ASSP.ASStoredProcs.Util.CountDistinctValues(
  [Product].[Product].[Product].MEMBERS,
  VBA!Left([Product].[Product].CurrentMember.Name,1))
select CountDistinctLetters on 0
from [Adventure Works]
```

we get it working in only 0.062 seconds.

---

## No OLAP Market shares for 2007

_Published 2008-06-16 10:12_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/16/no-olap-market-shares-for-2007.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/16/no-olap-market-shares-for-2007.aspx))_

Every year around March or April I am looking forward the [OLAP Report](http://www.olapreport.com/) site to see the OLAP market share numbers. Computing these numbers is not a simple task as Nigel Pendse explains on [http://www.olapreport.com/market.htm](http://www.olapreport.com/market.htm), and this kind of analysis really is not available anywhere else. This year again, I was waiting for the 2007 results to see by how much Microsoft increased its market share. March and April passed, then May passed, we are well into June, and the results didn’t show up. So I contacted Nigel, and here is what he told me (publishing with permission):

> _Mosha,_
>
> _Unfortunately, I don't think it's possible to calculate accurate OLAP market shares any more. Applix, Business Objects, Cognos and Hyperion were all acquired in the last year, and therefore no longer publish figures, so it's no longer possible to work out their OLAP revenues. Furthermore, in the year of acquisition, their figures are particularly distorted (sales people work very hard to close deals just before the acquisition, because they don't expect to keep the commission afterwards, so sales are high the quarter before the deals close, and weak the following quarter)._
>
> _Of, course, the disruption doesn't help sales in those companies, so I don't doubt that Microsoft increased its lead, its just that I don't have any good way any longer of calculating it. Generally, the new owners of those companies are not prepared to disclose product revenues._
>
> _Regards_
>
> _Nigel_

So after the wave of last year consolidations, it is no longer possible to have accurate estimates. But even without precise numbers, how the future looks like ? (emphasis is mine)

> _I may try again in the future, but at the moment, I can't think of a reliable way to calculate OLAP market shares. I think it's also less interesting than in the past, with fewer significant vendors remaining._
>
> _**Microsoft is clearly going to stay #1**._
>
> _Oracle+Hyperion will probably stay at #2, but its share is unlikely to rise._
>
> _IBM (Cognos+Applix) will stay at number 3; its share may rise a bit, particularly if IBM gives TM1 the promotion that Applix could not afford to do, but I think IBM will stay in #3._
>
> _SAP+BOBJ will stay in the next position._
>
> _MicroStrategy may gain share, but is unlikely to overtake SAP+BOBJ._
>
> _No other vendor comes close, so the top five aren't likely to change position any time soon._

Anyway, the picture below shows how the market share trends looked like until 2006 (source: OLAP Report)

[Image: image](http://www.olapreport.com/images/MarketShareTrend2006.png)

Calculating the market shares for consolidated companies based on 2006 positions

|  | 2006 Market share |
|---|---|
| Microsoft | 31.6% |
| Oracle+Hyperion | 21.7% |
| Cognos+Applix=IBM | 16.5% |
| SAP+Business Objects | 13.1% |
| Microstrategy | 7.3% |

**Update:** Turns out the numbers in this table are not accurate, because I forgot to account that Business Objects had acquired Cartesis and that SAP had acquired OutlookSoft. Anyway, Nigel has updated his [OLAP market share](http://www.olapreport.com/market.htm) page with deeper analysis of 2007 consolidation effect on market shares, and he has more accurate numbers.

---

## MDX Formatting with MDX Studio

_Published 2008-06-16 17:20 · Tags: mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/16/mdx-formatting-with-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/16/mdx-formatting-with-mdx-studio.aspx))_

Darren Gosbell put up a [blog post](http://geekswithblogs.net/darrengosbell/archive/2008/06/15/a-rose-by-any-other-name---mdx-formatting.aspx) about MDX Formatting, where he describes how he prefers to format MDX to look nice on the screen. So I thought – why to leave to a human something that machine can do. I decided to implement these rules (with some modifications) into MDX Studio. It became MDX Studio 0.2.8 release, available immediately for download at [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.2.8](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.2.8)

I only had couple of hours to work on it, so it is rough on the edges, and I will appreciate comments in the MDX Studio forum at [http://www.ssas-info.com/forum/MDXStudio](http://www.ssas-info.com/forum/MDXStudio). But basic staff like calculated members, named sets, subselects etc should work. (One known exception is set aliases).

The functionality is accessible through MDX –> Format menu. Here is example from Darren’s blog

```
with member measures.ptd as 'sum(periodstodate([Date].[Calendar].[Month],
[Date].[Calendar].currentmember),[Measures].[Sales Amount] )',format_string = "currency"
select   {[Measures].[Measures].[Sales Amount] ,measures.ptd} on 0,
{[Date].[Calendar].[Month].&[2003]&[2].children} on 1 from [Adventure Works] where
([Product].[Product Categories].[Category].&[1])
```

And here is how it looks after autoformatting:

```
WITH
  MEMBER measures.ptd AS
    sum(
      periodstodate(
        [Date].[Calendar].[Month],
        [Date].[Calendar].currentmember),
      [Measures].[Sales Amount])

    , format_string = "currency"
SELECT
  {
    [Measures].[Measures].[Sales Amount],
    measures.ptd
  } ON 0,
  [Date].[Calendar].[Month].&[2003]&[2].children ON 1
FROM [Adventure Works]
WHERE
  [Product].[Product Categories].[Category].&[1]
```

---

## Analysis Services protocol – official documentation

_Published 2008-06-30 15:57_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/06/30/analysis-services-protocol-official-documentation.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/06/30/analysis-services-protocol-official-documentation.aspx))_

One of my most popular blog posts was “[Analysis Services 2005 protocol - XMLA over TCP/IP](#analysis-services-2005-protocol---xmla-over-tcpip)”. Previously this information wasn’t available from anywhere else. But things changed today. Microsoft now has engaged in the “[Open Specification program](http://msdn.microsoft.com/en-us/library/cc216514.aspx)”. Citing from the web page:

> _Microsoft is providing open connections to its high-volume products—Windows Vista (including the .NET Framework), Windows Server 2008, SQL Server 2008, Office 2007, Exchange Server 2007, and Office SharePoint Server 2007—as well as additional information so that software developers, business partners and competitors can better interact with these Microsoft products or invent new solutions for customers._
>
> _As a developer, you now have full access to information about protocols, binary file formats, and other specifications for these products that can be used to create solutions._

(Yes, these include Office file format specifications!)

Since Analysis Services is part of SQL Server, the protocols for accessing Analysis Services are listed under “[Microsoft SQL Server Protocols](http://msdn.microsoft.com/en-us/library/cc678150.aspx)”. The most interesting one is

[[MS-SSAS9]: SQL Server Analysis Services Protocol Specification](http://msdn.microsoft.com/en-us/library/cc676961.aspx)

which documents Analysis Services 2005 protocol (and 2008 as well, since protocol didn’t change between these versions).

There is also

[[MS-SSAS8]: SQL Server Analysis Services Protocol Specification](http://msdn.microsoft.com/en-us/library/cc676956.aspx)

which documents Analysis Services 2000 protocol. However, this one would be much harder to go through, since AS2000 had “smart client” architecture, where client code was doing lots of work – MDX parsing, evaluation, caching etc – therefore the protocol between client and server is at much lower level than MDX queries and it is not easy to make sense out of it.

---

## MDX Studio Online – Format and Parse MDX

_Published 2008-07-01 00:55_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/01/mdx-formatting-and-parsing-on-the-web-with-mdx-studio-online-edition.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/01/mdx-formatting-and-parsing-on-the-web-with-mdx-studio-online-edition.aspx))_

MDX Formatting functionality [debuted](#mdx-formatting-with-mdx-studio) in MDX Studio 0.2.8, and judging by the amount of feedback I got on it – it became the most popular feature of MDX Studio ever ! Couple of people mentioned that for SQL formatting/beautifying needs, they would go online to sites like [www.sqlhere.com](http://www.sqlhere.com), which often do reasonable job for MDX as well. So this got me thinking that I could put MDX formatting functionality online as well. With little refactoring of MDX Studio code I was able to hack my first ever ASP.NET application, which became [MDX Studio Online Edition](http://mdx.mosha.com). This was a significant milestone, so I promoted version number to 0.3, and also promoted status from Alpha to Beta.

The MDX Studio Online can be accessed at [http://mdx.mosha.com](http://mdx.mosha.com)

In addition to “Format MDX” button, it also features “Parse” button, which does exactly the same as desktop version – it shows the MDX parse tree. Just like in desktop version, it can Format and Parse both queries (i.e. SELECT statements) and MDX Scripts (i.e. CREATE MEMBER/SET, SCOPE, assignments etc). ~~The biggest known feature which is lacking from MDX Studio formatting – is support for comments. Currently it just ignores the comments instead of carrying them forward into formatted statements. I still didn’t figured out how to do it, but this issue tops my todo list~~.

_**Update:** Big thanks to Nick Medveditskov who also has written his own MDX Formatter application – he told me the trick he used to preserve comments in formatted MDX, and this functionality is now implemented in MDX Studio deployed online._

Being an online application – you can use it right away, without any installation, so it can be especially handful for consultants working at customer site, where software installations are not allowed. Another great benefit of it being online application, is that everybody is always on the latest code, so all the hotfixes and version upgrades go live for everybody immediately (well the downside is that if I break something, then everybody is broken right away and there is no rollback, but this would never happen to me, of course, would it ?)

I would like to thanks several people who did smoke testing for this application before it went public and provided lots of very valuable feedback and advice, people from all around the world – Vladimir Stepa (Germany), [Vidas Matelis](http://www.ssas-info.com/VidasMatelisBlog/) (Canada), Greg Galloway (US), [Darren Gosbell](http://geekswithblogs.net/darrengosbell/) (Australia), [Ajit Singh](http://asmdx.blogspot.com/) (India) and [Chris Webb](http://cwebbbi.spaces.live.com) (UK). After all of them gave green light to the current version, I feel OK now to release it to public.

As usual please send your feedback about the tool to the MDX Studio forum at [http://www.ssas-info.com/forum/MDXStudio](http://www.ssas-info.com/forum/MDXStudio)

---

## The simpler MDX is – the better !

_Published 2008-07-04 20:25_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/04/the-simpler-mdx-is-the-better.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/04/the-simpler-mdx-is-the-better.aspx))_

Whenever I am asked “What is the single most important advice to write efficient MDX”, I always give same answer: The simpler MDX you write – typically the better performance you will get. The reasoning behind this is straightforward: If MDX is simple, it will be easier for the engine to understand and therefore to optimize it. I know that we all tend to think that we can do all kinds of tricks and outsmart engine, and sometimes it is true, but the engine becomes smarter and smarter with every release, and especially in AS2008. So the tricks which could’ve helped before, actually could be hurting more than helping.

And now, it seems that I am not the only one saying that ! Mark Whitehorn (my coauthor of “[Fast Track to MDX](http://www.amazon.com/Fast-Track-MDX-Mark-Whitehorn/dp/1846281741)” book) together with Keith Burns have just published a technical whitepaper “[Best Practices for Data Warehousing with SQL Server 2008](http://msdn.microsoft.com/en-us/library/cc719165(SQL.100).aspx)”. This seems to be a whitepaper focused specifically on the improvements in SQL 2008, and it includes section named “Write simpler MDX without worrying about performance”. Nice title, and in addition it has explanation of block computation mode.

I have really only couple of minor comments about it:

\- Block computation mode was **not** introduced in AS2008, it existed in AS2005 (I have plenty of examples in my blogs). AS2008 though, extended applicability of block computation mode very significantly.

\- Description of calculated member says that it is “running total of two consecutive years”, but the expression is not for running total, but rather for regular total, and also there is nothing specific about years in it. It will work with Month, Quarter, Day etc just as well.

\- I didn’t really understand the following statement “In most hierarchical structures we know that if data is present for one cell in 2003, it will be there for all cells in 2003. The trip to see if there is data for the previous period only needs to be carried out once”. I think this statement is really misleading. If data is present for one cell in 2003 – there is absolutely no guarantee that it will be present for all (even for any other) cells in 2003. The diagrams just above this statement show that in fact most of the cells don’t have data. What I think authors tried to say was that MDX function PrevMember doesn’t need to be called for every cell, because [2004].PrevMember will always result in [2003], and AS2008 is smart enough to make this evaluation only once, and then compute the entire subcube of 2003 for non-empty cells only

\- The example uses VISIBLE=**2** property on calculated member. I wonder why…

---

## Analyze MDX with MDX Studio

_Published 2008-07-13 22:29_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/13/analyze-mdx-with-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/13/analyze-mdx-with-mdx-studio.aspx))_

Always adhering to the MDX best practices could be a difficult quest to follow. While there is plenty of information out there, it is scattered across book, whitepapers, blogs, BOL, forum posts etc. And this information could be difficult to digest, and sometimes not clear how to apply in the specific scenarios. On top of that, not all the information out there is reliable. Some of it is outdated, and what used to help in one version of AS, could be bad practice in newer version. All this makes practitioner’s life very difficult. But it doesn’t have to be this way. For long time, I wanted to automate many of the checks for MDX best practices, and today I am happy to announce that this functionality is now part of MDX Studio. Starting with version 0.4.0, MDX Studio features the “Analyze” button. It goes through the MDX, analyzes it, and flags issues. To illustrate this better, let’s consider the following example:

```
WITH
 MEMBER
  Measures.WorkingDays AS
    Count(
      Filter(
        Descendants(
          [Date].[Calendar].CurrentMember
          ,[Date].[Calendar].[Date]
          ,SELF)
       ,  [Date].[Day of Week].CurrentMember.Name <> "1"
      )
    )
 MEMBER
  Measures.SalesPerWorkingDay AS
  '
    IIF(
     [Measures].[WorkingDays] IS NULL OR [Measures].[WorkingDays] = 0
     ,NULL
     ,[Measures].[Internet Sales Amount]/[Measures].[WorkingDays])
   '
SELECT [Measures].[SalesPerWorkingDay]  ON 0
, [Date].[Calendar].[Month].MEMBERS ON 1
FROM [Adventure Works]
```

In this example we are looking at sales per working day, where working day is defined as anything but Sunday. Let’s run Analyzer over this query and see what it will find out:

| Line | Column | Message | Link |
|---|---|---|---|
| 7 | 30 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#writing-multiselect-friendly-mdx-calculations) |
| 10 | 33 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#writing-multiselect-friendly-mdx-calculations) |
| 10 | 47 | Use IS operator to compare objects instead of comparing them by name | [More Info](#comparing-members-in-mdx) |
| 4 | 6 | Consider rewriting Count(Filter(set, cond)) construct as Sum(set, summator) with summator IIF(cond, 1, NULL) | [More Info](#optimizing-countfilter-expressions-in-mdx) |
| 3 | 7 | If you want to avoid division by zero - use 'value = 0' check, if you want to check whether cell is empty - use IsEmpty function, if you want to check that MDX member or tuple exists - use 'obj IS NULL' check | [More Info](#how-to-check-if-cell-is-empty-in-mdx) |
| 2 | 6 | Don't use single quotes for definitions of calculation Measures.SalesPerWorkingDay | [More Info](#to-quote-or-not-to-quote-in-expressions-of-mdx-calculations) |

It is easier to navigate through the messages in the desktop edition of MDX Studio, where clicking on the message highlights the relevant portion of the MDX. Also there messages can be sorted, hidden (on right-click context menu) or copy/pasted to Excel. Messages are followed by the link to more information how the particular rule can be applied.

The warning above are relatively simple, but MDX Studio Analyzer is capable of doing more sophisticated checks. Example of such check is detection of common subexpressions. For the following query

```
WITH
 MEMBER
  Measures.SalesPerWorkingDay AS
  '
    IIF(
     Count(
      Filter(
        Descendants(
          [Date].[Calendar].CurrentMember
          ,[Date].[Calendar].[Date]
          ,SELF)
       ,  [Date].[Day of Week].CurrentMember.Name <> "1"
      )
    ) = 0
     ,NULL
     ,[Measures].[Internet Sales Amount]
      /
       Count(
         Filter(
           Descendants(
             [Date].[Calendar].CurrentMember
             ,[Date].[Calendar].[Date]
             ,SELF)
          ,  [Date].[Day of Week].CurrentMember.Name <> "1"
         )
       )
    )
   '
SELECT [Measures].[SalesPerWorkingDay]  ON 0
, [Date].[Calendar].[Month].MEMBERS ON 1
FROM [Adventure Works]
```

MDX Studio Analyzer will report that the exactly same Count(Filter(…)) expression was used twice:

| Line | Column | Message |
|---|---|---|
| 15 | 9 | Same expression was used before at Line 3 Column 7. Consider eliminating common subexpressions for better performance and to take advantage of cache |

The difficult choice that I faced was – for which version of Analysis Services to tailor the messages – AS2005 or AS2008. While some of the advices would stay the same, many others are different, and in some cases are contradictory. For example, in AS2005, CASE operator was never optimized, so at certain scenarios it was better to use nested IIFs, but in AS2008, CASE is as optimized as IIF, so it is preferable to nested IIFs. Another example is NON_EMPTY_BEHAVIOR property, which often times is essential to get good performance in AS2005, but usually is not needed in AS2008, and is better to be removed. With AS2005 everybody recommends replacing IIFs with SCOPE whenever possible, but it is not needed with AS2008 etc. At the end I decided to go with AS2008 only – it just feels as a better investment for the future. AS2008 should be released almost any day now, and I expect much faster migration to it from AS2005, then what we saw with migration from AS2000 to AS2005. The reason is simple – migration to AS2008 from AS2005 is very smooth – all the fundamental concepts stay the same, both client and management object models stay code compatible etc.

One last thing to mention: Best practices are exactly what they are – best practices. It means, that most of the time using them you will be better off. However, they are absolute rules to be followed always. Sometimes there are exceptions from the rules. AS is a complex, feature-rich product, and MDX engine is probably the most sophisticated piece in it. Sometimes features interact in such a way, that some best practices might result in worse results. For example, one of the advices that MDX Studio will give is when it sees Filter(CrossJoin(…)), it will recommend using CrossJoin(Filter(…)) instead. It is common sense to reduce the size of the set before crossjoin’ing. But not only this is not always possible, but also there are rare cases where it would result in worse performance. So while you are encouraged to follow the best practices, always use them as a guide, and measure before and after applying the rules to make sure things do improve.

MDX Studio 0.4.0 is released with desktop and online versions simultaneously.

Desktop version can be downloaded from: [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.0](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.0)

Online version can be accessed at: [http://mdx.mosha.com](http://mdx.mosha.com)

As usual – please post your comments, suggestions, bug reports etc at [MDX Studio forum](http://www.ssas-info.com/forum/mdx-studio-f3/).

---

## Microsoft buys DATAllegro

_Published 2008-07-24 13:17_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/24/microsoft-buys-datallegro.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/24/microsoft-buys-datallegro.aspx))_

Official pressrelease: [http://www.datallegro.com/pr/7_24_08_microsoft_acquisition.asp](http://www.datallegro.com/pr/7_24_08_microsoft_acquisition.asp)

Curt Monash coverage: [http://www.dbms2.com/category/products-and-vendors/datallegro/](http://www.dbms2.com/category/products-and-vendors/datallegro/)

This is a huge win for Microsoft Data Warehousing (and therefore BI) strategy !

---

## Product Volatility: Optimizing MDX with MDX Studio

_Published 2008-07-29 21:38 · Tags: performance, mdx, mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/29/product-volatility-optimizing-mdx-with-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/29/product-volatility-optimizing-mdx-with-mdx-studio.aspx))_

In this article we will show how to take typical, everyday MDX and optimize it by simply following advices of MDX Studio Analyzer.

As a starting point, I will take “[Product Volatility](http://thomasianalytics.spaces.live.com/Blog/cns!B6B6A40B93AE1393!589.entry?9ad3d6b0)” example as published by Thomas Ivarson in his blog. It is a perfect example, because Thomas took a real business problem, and implemented it using very clean and straightforward MDX, just like I expect many MDX practitioners do. This MDX can be optimized, but some of these optimizations might not be obvious. Running MDX Studio Analyzer and following its advices takes the guesswork out of equation.

Here is the MDX that computes total number of products, number of products with sales increased from last month and number of products with sales decreased from last month:

```
WITH
  MEMBER Measures.TotNumberOfProducts AS
    Count
    (
      Descendants
      (
        [Product].[Product Categories].CurrentMember
       ,[Product].[Product Categories].[Product]
      )
    )
  MEMBER Measures.NumberOfSoldProductsIncreasing AS
    Count
    (
      Filter
      (
        NonEmpty
        (
          Descendants
          (
            [Product].[Product Categories].CurrentMember
           ,[Product].[Product Categories].[Product]
          )
         ,[Measures].[Internet Sales Amount]
        )
       ,
            (
              [Date].[Calendar].CurrentMember
             ,[Measures].[Internet Sales Amount]
            )
          -
            (
              [Date].[Calendar].PrevMember
             ,[Measures].[Internet Sales Amount]
            )
        > 0
      )
    )
  MEMBER Measures.NumberOfSoldProductsDecreasing AS
    Count
    (
      Filter
      (
        NonEmpty
        (
          Descendants
          (
            [Product].[Product Categories].CurrentMember
           ,[Product].[Product Categories].[Product]
          )
         ,[Measures].[Internet Sales Amount]
        )
       ,
            (
              [Date].[Calendar].CurrentMember
             ,[Measures].[Internet Sales Amount]
            )
          -
            (
              [Date].[Calendar].PrevMember
             ,[Measures].[Internet Sales Amount]
            )
        < 0
      )
    )
SELECT
  {
    [Measures].[TotNumberOfProducts]
   ,[Measures].[NumberOfSoldProductsIncreasing]
   ,[Measures].[NumberOfSoldProductsDecreasing]
  } ON 0
 ,[Date].[Calendar].[Month] ON 1
FROM [Adventure Works]
```

Executing this query with hot cache in MDX Studio produces the following perfmon counter statistics:

```
Time             : 359 ms
Calc covers      : 85
Cells calculated : 7672
Sonar subcubes   : 79
SE queries       : 76
Cache hits       : 76
Cache misses     : 3
Cache inserts    : 3
Cache lookups    : 79
```

The time looks good, but only because both the cube and the query are small. The number of SE queries should raise a red flag here. With only 114 cells in the result, why there were 76 SE queries ? Obviously, on more serious cubes, this will become a major performance issue. So, let’s run MDX Studio Analyzer and see what it has to say about this query. We get back the following list:

| Line | Col | Message | Link |
|---|---|---|---|
| 3 | 6 | If you are trying to count number of members in current selection - consider introducing special measure group for this dimension | [More Info](#counting-days-in-mdx) |
| 7 | 41 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate) |
| 12 | 6 | Consider rewriting Count(Filter(set, cond)) construct as Sum(set, summator) with summator IIF(cond, 1, NULL) | [More Info](#optimizing-countfilter-expressions-in-mdx) |
| 20 | 45 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate) |
| 27 | 34 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate) |
| 32 | 34 | MDX function 'PrevMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate) |
| 39 | 6 | Consider rewriting Count(Filter(set, cond)) construct as Sum(set, summator) with summator IIF(cond, 1, NULL) | [More Info](#optimizing-countfilter-expressions-in-mdx) |
| 47 | 45 | MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect | [More Info](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate) |
| 53 | 14 | Same expression was used before at Line 26 Column 14. Consider eliminating common subexpressions for better performance and to take advantage of cache |  |

Let’s go over this list and fix issue by issue.

**Line 3, Col 6: _If you are trying to count number of members in current selection - consider introducing special measure group for this dimension_**

The link points to “[Counting days in MDX](#counting-days-in-mdx)” blog. While we count here Products and not Days, the same technique applies here. These types of questions are best done not in MDX, but by introducing measure group, which only contains Products dimension, and single measure [Number Of Products] of type Count.

**Line 7, Col 41: MDX function 'CurrentMember' may raise an error or produce non-desired result when user applies multiselect**

Now, this is no longer a problem because of how we solved the previous warning ! Indeed, if we wanted to see total number of products across Bikes and Accessories categories, we would’ve added the following WHERE clause:

```
WHERE {[Product].[Category].&[1],[Product].[Category].&[4]}
```

It fails with the original query, but works fine with Count measure [Number of Products]

**Lines 12/39, Col 6: Consider rewriting Count(Filter(set, cond)) construct as Sum(set, summator) with summator IIF(cond, 1, NULL)**

This is a common construct, and as shown in the link to the “[Optimizing Count(Filter(…)) expressions in MDX](#optimizing-countfilter-expressions-in-mdx)”, it performs much better if rewritten to use Sum. But before we do this rewrite, let’s take a look at the next warning:

**Line 53, Col 14: Same expression was used before at Line 26 Column 14. Consider eliminating common subexpressions for better performance and to take advantage of cache**

If we click on this message, the expression in question is the following:

```
            (
              [Date].[Calendar].CurrentMember
             ,[Measures].[Internet Sales Amount]
            )
          -
            (
              [Date].[Calendar].PrevMember
             ,[Measures].[Internet Sales Amount]
            )
```

Indeed, this expression represents Sales Growth, so we can isolate it into separate calculated member. But before we write the exact expression for the calculated member, let’s look deeper into the original expression. It features Count(Filter(NonEmpty(…))) construct, i.e. only products which had sales in current month are considered for increasing/decreasing calculation. I.e. even if product had sales in the previous month, but not in the current month, it won’t be counted in the number of products with decreasing sales. In order to repeat the same logic, the expression would be

```
  [Sales Growth] =
    IIF
    (
      IsEmpty([Measures].[Internet Sales Amount])
     ,NULL
     ,
        [Measures].[Internet Sales Amount]
      -
        (
          [Date].[Calendar].PrevMember
         ,[Measures].[Internet Sales Amount]
        )
    )
```

For more details why IIF(cond, NULL, exp) is good for performance, read “[Performance of IIF function in MDX](#performance-of-iif-function-in-mdx)” blog. Now, putting all of together so far, we will get the following query:

```
WITH
  MEMBER [Sales Growth] AS
    IIF
    (
      IsEmpty([Measures].[Internet Sales Amount])
     ,NULL
     ,
        [Measures].[Internet Sales Amount]
      -
        (
          [Date].[Calendar].PrevMember
         ,[Measures].[Internet Sales Amount]
        )
    )
  MEMBER PositiveGrowth AS
    IIF
    (
      [Measures].[Sales Growth] > 0
     ,1
     ,NULL
    )
  MEMBER Measures.NumberOfSoldProductsIncreasing AS
    Sum
    (
      Descendants
      (
        [Product].[Product Categories].CurrentMember
       ,[Product].[Product Categories].[Product]
      )
     ,[Measures].[PositiveGrowth]
    )
  MEMBER NegativeGrowth AS
    IIF
    (
      [Measures].[Sales Growth] < 0
     ,1
     ,NULL
    )
  MEMBER Measures.NumberOfSoldProductsDecreasing AS
    Sum
    (
      Descendants
      (
        [Product].[Product Categories].CurrentMember
       ,[Product].[Product Categories].[Product]
      )
     ,[Measures].[NegativeGrowth]
    )
SELECT
  {
    [Measures].[Number Of Products]
   ,[Measures].[NumberOfSoldProductsIncreasing]
   ,[Measures].[NumberOfSoldProductsDecreasing]
  } ON 0
 ,[Date].[Calendar].[Month] ON 1
FROM [Adventure Works];
```

When executed in MDX Studio, we get the following perfmon statistics:

```
Time             : 171 ms
Calc covers      : 15
Cells calculated : 1993
Sonar subcubes   : 6
SE queries       : 3
Cache hits       : 7
Cache misses     : 5
Cache inserts    : 5
Cache lookups    : 12
```

This is now much better than before, there are only 3 SE queries. All of the performance warnings have been addressed, but we still have warnings about CurrentMember not working well with multiselect. Indeed, when we put multiselect on product categories on Bikes and Accessories, we get errors for number of increasing and decreasing products. Links to “[Writing multiselect friendly MDX calculations](#writing-multiselect-friendly-mdx-calculations)” and “[Multiselect friendly MDX for calculations looking at current coordinate](#multiselect-friendly-mdx-for-calculations-looking-at-current-coordinate)” blogs are helpful to understand what the problem is. Unfortunately, there is no universal solution, and each case needs to be evaluated differently.

In this scenario, we can use apply to Sum(Descendants(…), exp) very similar technique that we applied to Count(Descendants(…)). The idea is not to use Descendants function, which forces us to use CurrentMember, which in turn fails on multiselect, but to put the expression “exp” directly on the Product attribute. In order to do that, we need to create fake measure in the measure group - “Num Products Increased”. It is bound to NULL expression, so this measure will always be NULL, and therefore won’t take any space in storage. But since this measure will have aggregation function Sum, it will properly aggregate when assigned expressions inside MDX Script.

We will use MDX Studio to emulate MDX Script too (MDX Studio has a feature, where it automatically uses cube selected in the dropdown list to resolve current cube used in script statements).

Here is the MDX:

```
CREATE
  [Sales Growth] =
    IIF
    (
      IsEmpty([Measures].[Internet Sales Amount])
     ,NULL
     ,
        [Measures].[Internet Sales Amount]
      -
        (
          [Date].[Calendar].PrevMember
         ,[Measures].[Internet Sales Amount]
        )
    );
```

```
(
  [Product].[Product Categories].[Product]
 ,[Measures].[Num Products Increased]
) =
  IIF
  (
    [Measures].[Sales Growth] > 0
   ,1
   ,NULL
  );
```

```
SELECT
  {
    [Measures].[Number Of Products]
   ,[Measures].[Num Products Increased]
  } ON 0
 ,[Date].[Calendar].[Month] ON 1
FROM [Adventure Works]
WHERE
  {
    [Product].[Category].&[1]
   ,[Product].[Category].&[4]
  };
```

It’s performance characteristics are even slightly better than the query before:

```
Time             : 31 ms
Calc covers      : 6
Cells calculated : 76
Sonar subcubes   : 1
SE queries       : 1
Cache hits       : 2
Cache misses     : 0
Cache inserts    : 0
Cache lookups    : 2
```

Not to mention the fact that it works just fine with multiselect on products ! This is a great example, where fixing MDX to work properly in multiselect scenarios, has the side effect of improving performance.

We still have warnings about PrevMember with respect to multiselect on the Time dimension. It is more difficult problem, since the definition of “Sales Growth” when there is multiselect on the Time dimension is ambiguous.

---

## SQL PASS Summit 2008 and MS BI Conference 2008

_Published 2008-07-31 23:59_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/07/31/sql-pass-summit-2008-and-ms-bi-conference-2008.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/07/31/sql-pass-summit-2008-and-ms-bi-conference-2008.aspx))_

[SQL PASS Summit 2008](http://summit2008.sqlpass.org/) and [Microsoft Business Intelligence Conference 2008](http://www.msbiconference.com/Pages/default.aspx) are two major conferences targeting very similar audiences. And this year both conferences are happening in the same location very close to each other (there is just one month separating them). Thus, many SQL BI professionals are [forced](http://cwebbbi.spaces.live.com/blog/cns!7B84B0F2C239489A!2033.entry) to [choose](http://www.ssas-info.com/forum/viewtopic.php?f=6&t=209&start=0&st=0&sk=t&sd=a) which one to attend. And this time the choice is not an easy one. Here is a comparison table:

|  | SQL PASS Summit 2008 | Microsoft Business Intelligence Conference 2008 |
|---|---|---|
| Keynotes | Ted Kummert, Tom Casey, David J. DeWitt<br>[http://summit2008.sqlpass.org/keynotes.html](http://summit2008.sqlpass.org/keynotes.html) | Kurt DelBene, Stephen Elop, Ted Kummert<br>[http://www.msbiconference.com/pages/speakers.aspx](http://www.msbiconference.com/pages/speakers.aspx) |
| Tracks | • Application Development<br>• Business Intelligence<br>• Database Application<br>• Professional Development | • Microsoft BI Platform and Infrastructure<br>• Microsoft BI Clients and Applications<br>• Deployment and Best Practices<br>• Customer and Industry Solutions<br>• Business Value of Business Intelligence<br>• Partner Training Track |
| Sessions | Over 130 technical sessions<br>[http://summit2008.sqlpass.org/program-sessions.html](http://summit2008.sqlpass.org/program-sessions.html) | 65 breakout sessions<br>[http://www.msbiconference.com/pages/tracksandsessions.aspx](http://www.msbiconference.com/pages/tracksandsessions.aspx) |
| Extras | 14 preconference full day seminars | Chalk talks |
| SSAS specific sessions | • Optimizing Dimension Designs in SSAS , Dave Fackler<br>• Creating an SSIS, SSAS and SSRS monitoring solution with SSIS, SSAS and SSRS , Chris Webb<br>• Do It Right: Best Practices for Analysis Services 2005 and 2008, Craig Utley<br>• Troubleshooting MDX Query Performance , Stacia Misner<br>• Deep dive into MDX (precon) - Mosha Pasumansky | • Avoiding Common SQL Server Analysis Services Mistakes, Craig Utley<br>• Designing High Performance Cubes in SQL Server 2008 Analysis Services, T.K. Anand<br>• SQL Server Analysis Services Performance Monitoring, Carl Rabeler<br>• Manageability and Scalability Improvements in Microsoft SQL Server 2008 Analysis Services, T.K. Anand<br>• Optimizing Query Performance in Microsoft SQL Server 2008 Analysis Services, T.K. Anand |
| Dates | November 18-21, 2008 | October 6-8, 2008 |
| Location | Washington State Convention & Trade Center,<br>Seattle WA. | Washington State Convention & Trade Center,<br>Seattle WA. |

Last year MS BI Conference was criticized for lack of technical sessions, but this year the list looks pretty strong, and totally comparable to the PASS’s one. In fact, comparing the SSAS specific sessions, it’s easy to notice that there is overlap. Craig Utley’s session is probably going to be the same. Each conference also features dedicated session on MDX performance. But there is plenty of different content, of course. Each conference has its own extras. PASS packs two days of preconference seminars, which are full day sessions. MS BI Conference, on the other hand, offers so called “chalk talks”, which were very popular last year. This time they are supposedly better organized – i.e. held in the real rooms with not only whiteboard, but computer and projector as well (the list of chalk talks is supposed to be published by next week).

Overall not an easy choice. Luckily for me, I don’t have to choose between the two – since both are in Seattle – I am going to attend both of them ! Actually, I have speaking engagements in both of them. In SQL PASS, I have “[Deep dive to MDX](http://summit2008.sqlpass.org/precon-mosha-pasumansky.html)” preconference seminar, (the [same one](#outline-of-the-deep-dive-to-mdx-pass-presentation) I was supposed to do last year, but it got [canceled](#pass-presentation-canceled-)). And in MS BI Conference, I will be hosting the chalk talk “Got MDX problems ? MDX Studio to the rescue !”.

So make your decisions, the registrations are open !

---

## Intellisense in MDX Studio

_Published 2008-08-22 01:50 · Tags: mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/08/22/intellisense-in-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/08/22/intellisense-in-mdx-studio.aspx))_

With Visual Studio and other modern IDEs, Intellisense became a must have tool in the developer’s toolset, boosting productivity. MDX developers have [asked](https://connect.microsoft.com/SQLServer/feedback/ViewFeedback.aspx?FeedbackID=334135) for it, but full, context-dependant intellisense wasn’t available. Until now. [MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm) now features comprehensive support for intellisense. The first version with usable intellisense support is [0.4.4](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.4). (As usual, please visit [MDX Studio forum](http://www.ssas-info.com/forum/viewforum.php?f=3) to leave feedback and to find out about new releases).

The following screenshots show some (but certainly not all!) of the MDX Studio intellisense capabilities:

User starts typing new MDX statement

[Image: image](http://www.mosha.com/msolap/images/intellisense_keyword.png)

It picks the “SELECT” keyword from the first two letters “se”. User can either keep typing, or hit Space or Enter to do auto-complete this keyword.

[Image: image](http://www.mosha.com/msolap/images/intellisense_function.png)

The auto-completion is aware of the cube metadata when MDX Studio is connected to the server. So when user typed “D”, the auto-completion list featured MDX functions starting with “D”, MDX keywords starting with “D” but also appropriate metadata objects, in this case – dimensions, starting with “D”.

[Image: image](http://www.mosha.com/msolap/images/intellisense_tooltip.png)

Once “Descendants” function is chosen, the tooltip shows what arguments it takes

[Image: image](http://www.mosha.com/msolap/images/intellisense_hierarchies.png)

The auto-completion list is context-aware, since [Date] is dimension name, it now offers all of the hierarchies of the Date dimension.

[Image: image](http://www.mosha.com/msolap/images/intellisense_property.png)

The auto-completion is also aware of MDX type system. Now it understands that [Date].[Calendar] is hierarchy, therefore it offers MDX methods and properties which can be applied to the hierarchy, as well as levels of this hierarchy.

[Image: image](http://www.mosha.com/msolap/images/intellisense_cubes.png)

Intellisense is also location-aware. In this case, the user just typed the “FROM” keyword, so auto-completion list offers list of cubes in the current database which can be used in the FROM clause.

There are more features in MDX Studio Intellisense, like parenthesis matching etc. Hopefully this will make MDX developers more productive.

---

## Parent-Child Dimension Table Naturalizer

_Published 2008-08-25 23:22 · Tags: tools_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/08/25/parent-child-dimension-table-naturalizer.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/08/25/parent-child-dimension-table-naturalizer.aspx))_

Parent-Child dimensions is an important feature of Analysis Services. Parent-Child dimension allow flexibility in the dimension modeling for scenarios such as Bill Of Materials, Chart of Accounts, Employee Organization Structure and others. However, this flexibility comes with the cost. Overuse of parent-child can cause performance problems. Additionally, there are some semantic quirks which can cause problems with calculations – such as parent-child not decoding related attributes like the normal dimensions do. So in some cases it is advisable to convert parent-child hierarchy to the regular multi-level hierarchy. This process of conversion is not a trivial one and it includes several steps.

Jon Burchel, Senior Support Escalation Engineer in Microsoft, looked deeper into this problem, and came up with the tool called “[Analysis Services Dimension Table Naturalizer](http://www.codeplex.com/PCDimNaturalize)” (or PCDimNaturalizer), which automates conversion of parent-child dimensions to regular ones. He put the project on [www.codeplex.com](http://www.codeplex.com) – meaning that all the source code is available as well.

Unlike most open source projects (at least on codeplex), this one is extensively documented (I guess Jon, being a support engineer, really understands the value of good documentation).

The PCDimNaturalizer can be used from command line, with UI and it also exposes object model allowing it to be embedded in the .NET application or SSIS package. I am sure this tool will be useful for many Analysis Services practicioners.

PCDimNaturalizer project at codeplex: [http://www.codeplex.com/PCDimNaturalize](http://www.codeplex.com/PCDimNaturalize)

---

## Drillthrough on calculated measures

_Published 2008-09-01 22:40 · Tags: mdx, stored procedure_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/01/drillthrough-on-calculated-measures.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/01/drillthrough-on-calculated-measures.aspx))_

[Drillthrough](http://msdn.microsoft.com/en-us/library/ms345125.aspx) is a great feature of Analysis Services, but it has a limitation – only cells without calculations covering them can be drilled through. This automatically rules out drillthrough for calculated members in general and calculated measures in particular. This limitation has been a subject to much debate in forums and blogs. It has been logged on connect site as “[Enable drillthrough on calculated measures](https://connect.microsoft.com/SQLServer/feedback/ViewFeedback.aspx?FeedbackID=225212)” suggestion, where it gathered strong support. And competition [struggles](http://sourceforge.net/tracker/index.php?func=detail&aid=1945689&group_id=35302&atid=414616) with very similar issues as well.

While there is no universal solution to this problem, in this article we will show how many practical particular cases can be solved in AS2005. Let’s first understand what does it mean to drill through on calculated measure. According to the [definition](http://msdn.microsoft.com/en-us/library/ms145964.aspx):

> “Drillthrough is the operation in which a user specifies a single cell and the Analysis server returns the most detail level data that contributed to that cell.”

For the regular cells it is pretty straightforward to figure out which detailed level data contributed to them, but in case of arbitrary calculation, it can be very tricky. Basically, one needs to reverse engineer the expression of the calculation, find out all the dependencies, and drill through to each one of them. But in case of simple calculations, such dependencies are obvious. Let’s consider the [Internet Gross Profit] calculated measure from the Adventure Works cube. It is defined as

```
Create Member CurrentCube.[Measures].[Internet Gross Profit]

 AS [Measures].[Internet Sales Amount] - [Measures].[Internet Total Product Cost],

Format_String = "Currency";
```

It is obvious, that [Internet Gross Profit] is computed from two real measures: [Internet Sales Amount] and [Internet Total Product Cost]. But how can we convey this to the engine, since no matter what the expression of the calculated measure is, the DRILLTHROUGH statement is going to fail on it. The trick here is to build a DRILLTHROUGH statement which redirects from calculated measure to the real measures it derived from. Below are the exact steps in order to achieve that:

1\. Define new action. Note, that it cannot be “Drillthrough action”, since it won’t even apply to calculated measures. Just a regular action.

2\. Set the “Action Target” property to “Cells” – after all drillthrough is done on cells

3\. Since the “Target Object” for cells actions is always “All cells”, we will use condition to constrain our action just to the desired calculated measure. In the “Condition” property set the following expression

```
Measures.CurrentMember IS [Measures].[Internet Gross Profit]
```

4\. “Action Type” needs to be set to “Rowset”, since drillthrough returns rowset.

5\. Set the “Caption” to “Drillthrough”, so in UI of the client tool it will show up with this title, and it will be obvious to the user.

6\. “Action Expression” is the most important property. Here we need to build the MDX DRILLTHROUGH statement which redirects to two real measures. The MDX DRILLTHROUGH does not allow multiple cells to appear in the SELECT clause. So how will we get two measures ? We will use the fact that both of them belong to the same measure group, and instead of putting them into the SELECT clause, we will send them to RETURN clause. Building custom return clause also has a benefit of having flexibility to choose which attributes will show up in the result of drillthorugh. By default all the granularity attributes of the measure group will be there, but we can include less or more attributes. We also get to decide on the actual content in these attribute columns – whether we want keys, names, unique names etc. Here is how the RETURN clause may look like:

```
RETURN
 [Internet Sales].[Internet Sales Amount]
,[Internet Sales].[Internet Total Product Cost]
,NAME([$Date].[Date])
,NAME([$Customer].[Customer])
,NAME([$Product].[Product])
,NAME([$Promotion].[Promotion])
,NAME([$Source Currency].[Source Currency Code])
,NAME([$Sales Reason].[Sales Reason])
```

In order for drillthrough to address the correct cell, we need to put current cell coordinates into the SELECT clause. One way of doing it would be to write long MDX string concatenation, using \<hierarchy>.CurrentMember.UniqueName subexpression for every hierarchy in the cube. However, this is tedious and error-prone approach. There are hundreds of hierarchies, new ones can be added, old ones removed or renamed etc. Instead, we can just call stored procedure which will enumerate all the current coordinates (note that we could’ve done the same with the RETURN clause too).

[Analysis Services Stored Procedures Project](http://www.codeplex.com/ASStoredProcedures) (ASSP) actually features some sprocs very similar to what we need here, under [FindCurrentMembers](http://www.codeplex.com/ASStoredProcedures/Wiki/View.aspx?title=FindCurrentMembers) class. Similar, but not quite what we need. In our particular case, we want to skip measures (because we are hardcoded them), and also for brevity, we need to consider only attribute hierarchies. Below source code achieves just that:

```
public static string CurrentCellAttributes()
{
    // start with empty string
    string coordinate = String.Empty;
    bool first = true;
    foreach (Dimension d in Context.CurrentCube.Dimensions)
    {
        // skip measures
        if (d.DimensionType == DimensionTypeEnum.Measure)
            continue;

        foreach (Hierarchy h in d.AttributeHierarchies)
        {
            // skip user hierarchies - consider attribute and parent-child hierarchies
            // (parent-child is both user and attribute hierarchy)
            if (h.HierarchyOrigin == HierarchyOrigin.UserHierarchy)
                continue;
            if (!first)
                coordinate += ",";
            first = false;
            coordinate += h.CurrentMember.UniqueName;
        }
    }

    return coordinate;
}
```

Now, equipped with this powerful stored procedure, we can build the expression for the action:

```
"DRILLTHROUGH MAXROWS 100 SELECT (" +
ASSP.ASStoredProcs.FindCurrentMembers.CurrentCellAttributes()
+ ") ON 0 FROM [Adventure Works]
RETURN
 [Internet Sales].[Internet Sales Amount]
,[Internet Sales].[Internet Total Product Cost]
,NAME([$Date].[Date])
,NAME([$Customer].[Customer])
,NAME([$Product].[Product])
,NAME([$Promotion].[Promotion])
,NAME([$Source Currency].[Source Currency Code])
,NAME([$Sales Reason].[Sales Reason])
"
```

We are done ! Now if we deploy this action, any client that supports actions (such as Excel 2007 or cube browser), on the right click on cell under [Internet Gross Profit] calculated measure, we will see additional menu item “Drillthrough”, and clicking on it will bring the most detail level data that contributed to that cell.

---

## Finding lowest common ancestor in set

_Published 2008-09-02 22:02_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/02/finding-lowest-common-ancestor-in-set.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/02/finding-lowest-common-ancestor-in-set.aspx))_

[This thread](http://forums.microsoft.com/TechNet/ShowPost.aspx?PostID=3812716&SiteID=17) on MSDN forums asks seemingly easy question – given a multiple selection of elements in the parent-child hierarchy – how to find lowest common ancestor among them ? While it is fairly easy to do using stored procedure, it turned out to be far from trivial using pure MDX. Here is my solution to this puzzle, it isn’t fully optimized, I cared more to keep it simple to understand instead.

Below is my solution, applied to the example of set

```
{
  [Employee].[Employees].&[289]
 ,[Employee].[Employees].&[281]
 ,[Employee].[Employees].&[296]
}
```

The right answer for this example is [Brian Welcker](http://blogs.msdn.com/bwelcker/) (of Reporting Services fame). If you have simpler or more elegant solution – I invite the competition ! My solution follows:

```
WITH
  // This is example set
  SET SelectedEmployees AS
    {
      [Employee].[Employees].&[289]
     ,[Employee].[Employees].&[281]
     ,[Employee].[Employees].&[296]
    }
  // We compute the highest level in the set, since
  // lowest common ancestor has to be at or above this level
  MEMBER HighLevel AS
    Min
    (
      SelectedEmployees
     ,[Employee].[Employees].CurrentMember.Level.Ordinal
    )
  // Set of all common ancestors
  SET CommonAncestors AS
    Filter
    (
      // go over ancestors of the first element in the set
      Ascendants(SelectedEmployees.Item(0)) AS iter
     ,
        // discard those below lowest possible common level
        [Employee].[Employees].CurrentMember.Level.Ordinal <= HighLevel
      AND
        // Check that all the ancestors at given level
        // are the same
          Generate
          (
            SelectedEmployees
           ,Ancestors
            (
              [Employee].[Employees].CurrentMember
             ,iter.Current.Item(0).Level
            )
          ).Count
        = 1
    )
  // Pick lowest common ancestor among all common ancestors
  SET LowestCommonAncestor AS
    // get first element
    Head
    (
      // ...of the reversed hierarchization
      Hierarchize
      (
        CommonAncestors
       ,POST
      )
     ,1
    )
SELECT
  LowestCommonAncestor ON 0
FROM [Adventure Works];
```

**Update:** Gerhard Brueckl has offered another, more elegant solution. It has clever use of the fact that EXISTING over the parent-child hierarchy is going to bring all of the ancestors too, so there is no need to do extra Generate(…, Ascendants()). Here is Gerhard solution:

```
WITH
  SET selected_employees AS
    {(EXISTING [Employee].[Employees].MEMBERS)}
  SET common_ancestors AS
    {
      Filter
      (
        selected_employees
       ,
          Intersect
          (
            [Employee].[Employees].CurrentMember.Level.MEMBERS
           ,selected_employees
          ).Count
        = 1
      )
    }
  MEMBER [Measures].LCA AS
    Tail
    (
      common_ancestors
     ,1
    ).Item(0).Name
SELECT
  [Measures].LCA ON COLUMNS
FROM [Adventure Works]
WHERE
  {
    [Employee].[Employees].&[289]
   ,[Employee].[Employees].&[281]
   ,[Employee].[Employees].&[296]
  };
```

---

## Inspecting calculation dependencies with MDX Studio

_Published 2008-09-07 17:52 · Tags: mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/07/inspecting-calculation-dependencies-with-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/07/inspecting-calculation-dependencies-with-mdx-studio.aspx))_

[MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm) is a universal tool for developing, debugging and analyzing MDX. With [0.4.6 release](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.6), there is a new feature in MDX Studio which allows to inspect and analyze dependencies between different calculations. Dependencies are automatically calculated whenever Parse Tree is built, and can be accessed in the dedicated tab. The picture below shows some dependencies from the MDX Script of Adventure Works sample cube (click on image for larger picture).

[Image: image](http://www.mosha.com/msolap/images/AdvWorksCalcDependencies_WEB.PNG) ([link](http://www.mosha.com/msolap/images/AdvWorksCalcDependencies.PNG))

Of course, such a picture could be overwhelming, therefore there is a helper navigational grid on the left side. For every object participating in the dependency graph, it shows number of objects it depends on (either directly or indirectly) and number of objects depending on it (either directly or indirectly). Clicking on object name shows all the dependencies of that object, whereas clicking on number shows only outgoing or incoming dependencies accordingly. For example, we now can quickly find out which object most of other objects depend on. In Adventure Works example, these are measures Reseller Sales Amount and Sales Amount with 6 dependencies each. Internet Sales Amount follows closely with 5 dependencies.

[Image: image](http://www.mosha.com/msolap/images/ResselerSalesAmountDependencies.PNG)

To some degree, Adventure Works is not very interesting example to work with. Every object there either depends on others, or others depend on it, but never both. I.e. one of the numbers in either Out or In columns is always zero. This doesn’t make very complicated graphs, just one level of indirection. But MDX Studio is capable of following arbitrary number of dependencies computing transitive closure on either outgoing or incoming edges.

Here is more interesting example:

```
CREATE [Measures].[Internet Gross Profit] =
     [Measures].[Internet Sales Amount]
    -
     [Measures].[Internet Total Product Cost];

CREATE [Measures].[Internet Gross Profit Margin] =
     [Measures].[Internet Gross Profit]
    /
     [Measures].[Internet Sales Amount];

CREATE [Measures].[YTD Gross Profit] =
    Sum(YTD([Date].[Calendar]), [Measures].[Internet Gross Profit]);

CREATE [Measures].[Previous Period YTD Gross Profit] =
    ([Date].[Calendar].PrevMember, [Measures].[YTD Gross Profit]);

CREATE [Measures].[Previos Period Gross Profit] =
    ([Date].[Calendar].PrevMember, [Measures].[Internet Gross Profit]);
```

And here is how the full graph of dependencies for Internet Gross Profit will look like (it has 4 dependant and 2 depending objects)

[Image: image](http://www.mosha.com/msolap/images/ChainCalcDependencies.PNG)

The earliest build of MDX Studio which supports this functionality can be downloaded from here:

[http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.6](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.6) (but always check for later release!).

Special thanks to Greg Galloway, who suggested the idea of dependency viewer (on Friday, and I liked it so much, I implemented it over the weekend).

As usual, please report all problems and make suggestions in [MDX Studio Forum](http://www.ssas-info.com/forum/viewforum.php?f=3).

---

## Ratio to “Parent on Rows” in MDX

_Published 2008-09-11 23:15 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/11/ratio-to-parent-on-rows-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/11/ratio-to-parent-on-rows-in-mdx.aspx))_

Every now and then the issue of computing a generic “ratio to parent” calculation comes up. There is a good overview of the problem in Darren Gosbell’s blog “[MDX ratio of current parent issue](http://geekswithblogs.net/darrengosbell/archive/2008/07/26/mdx-ratio-of-quotcurrent-parentquot-issue.aspx)”. I want to pick up the conversation where Darren left it:

> _It is technically possible to get "kind of" close doing something like the following using the Axis() function: \<MDX fragment skipped> which sort of gives us a "Percent of Row parent" calculation and this is probably the best you can do, but if you crossjoin multiple hierarchies on the row axis we are in trouble again._

I am not big fan of calculation which depends on the content of axis, mostly because when result of the same expression at the same coordinates differ from query to query (and this happens when expression uses Axis function), the whole caching is destroyed, and as a result performance suffers. However, if there is a real business requirement to build calculated member like that – it is certainly possible, and in most generic way, which will work no matter how many hierarchies are in the row axis. What’s more interesting, it is even possible to do it in pure MDX, and [this MSDN forum thread](http://forums.microsoft.com/MSDN/ShowPost.aspx?PostID=3800050&SiteID=1) provides different approaches. However, none of these approaches is practical one. The practical solution is to use the following stored procedure:

```
public decimal RatioToParent(Set axis, Expression exp)
{
    Hierarchy h = null;

    // Iterate over all hierarchies in the set
    int cHier = axis.Hierarchies.Count;
    int iHier;
    for (iHier = cHier-1; iHier >= 0; iHier--)
    {
        h = axis.Hierarchies[iHier];
        // and find the hierarchy where the current member is not yet at the highest possible level
        if (h.CurrentMember.ParentLevel.LevelNumber > 0)
            break;
    }

    // If there were no such hierarchy found - report ratio of 100%
    if (h == null || iHier < 0)
        return 1;

    // Since current member in this hierarchy is not yet at the highest level, we can safely call .Parent
    TupleBuilder tb = new TupleBuilder(h.CurrentMember.Parent);
    // and divide value at current cell by the value of its parent
    return (decimal)exp.Calculate(null) / (decimal)exp.Calculate(tb.ToTuple());
}
```

The way to use this stored procedure in the definition of calculated member is as in the following query – we have three different hierarchies on rows, and all the ratios come back correctly

```
WITH
  MEMBER Measures.SalesRatioToParent AS
    IIF
    (
      IsEmpty([Measures].[Sales Amount])
     ,null
     ,ASSP.ASStoredProcs.SetOperations.RatioToParent
      (
        Axis(1).Item(0)
       ,[Measures].[Sales Amount]
      )
    )
   ,FORMAT_STRING = 'Percent'
   ,NON_EMPTY_BEHAVIOR = [Measures].[Sales Amount]
SELECT
  {
    [Measures].[Sales Amount]
   ,[Measures].[SalesRatioToParent]
  } ON 0
 ,NON EMPTY
    (
      [Promotion].[Promotion Category].MEMBERS
     ,[Product].[Category].MEMBERS
     ,[Sales Territory].[Sales Territory].MEMBERS
    ) ON 1
FROM [Adventure Works];
```

Note the careful combination of IsEmpty([Sales Amount], NULL, …) construct and NON_EMPTY_BEHAVIOR. The condition of IIF ensures that NON_EMPTY_BEHAVOIR is set correctly in this scenario

I added RatioToParent function to my local copy of [Analysis Services Stored Procedures](http://www.codeplex.com/ASStoredProcedures) project, I hope that it will get approved and become part of the official ASSP release.

---

## Hierarchical trace profiling with MDX Studio

_Published 2008-09-21 18:30 · Tags: mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/21/hierarchical-trace-profiling-with-mdx-studio.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/21/hierarchical-trace-profiling-with-mdx-studio.aspx))_

Profiling and tracing functionality of Analysis Services is very valuable in analyzing query performance. Trace contains wealth of information about what is happening in the server. However, I found out, that this information might not be very easy to digest. Profiler just shows flat list of lines and lines of trace events. However, there is an inherited hierarchical grouping of events. For example, within Non Empty processing, we may have multiple SE queries, each one triggering several partition queries etc. It is difficult to pick up this hierarchical grouping from the trace, partly because design of trace events is somewhat inconsistent. Some [events](http://msdn.microsoft.com/en-us/library/microsoft.analysisservices.traceeventclass.aspx) have clear Begin/End boundaries – like QueryBegin/QueryEnd events, others have only one event at the end – like QuerySubcube, yet others in addition to Begin/End pair also have multiple “Current” events in the middle – like SerializeResultsCurrent. And while some important fragments of query execution have special events – like NON EMPTY and Serialize Results, others don’t – like calculate query named sets and axes etc. New release of [MDX Studio](http://www.mosha.com/msolap/mdxstudio.htm) (version 0.4.7 – can be downloaded [here](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.7)) solves the above mentioned problems as much as possible. It features the “Profile” button (right next to “Execute” and “Debug” buttons), which produces the hierarchical trace view for the query.

Let’s take a look at the following example:

```
SELECT
  {
    [Measures].[Reseller Sales Amount]
   ,[Measures].[Internet Sales Amount]
  } ON 0
 ,NON EMPTY
    (
      [Date].[Date].MEMBERS
     ,[Product].[Subcategory].MEMBERS
    ) ON 1
FROM [Adventure Works];
```

If we profile it in MDX Studio we will get the following trace:

[Image: image](http://www.mosha.com/msolap/images/mdxstudio_profile_hiertrace.png)

We see in this picture that the query execution consisted of two major steps – NON EMPTY and serialization of results. NON EMPTY took 14.6% of the time, and serialization of results took 85.34% of the time. Within NON EMPTY, there were 8 subcube events, 6 of them coming from cache and 2 requiring query to partitions, and querying of 4 partitions in Reseller Sales measure group took 17.02% of NON EMPTY and 2.5% of the total time, and the same for the Internet Sales measure group (not surprisingly, these numbers are in agreement with perfmon counters reported on the left).

It is well known, that performance of MDX query depends a lot on what data (and if any) is in the server’s cache. Therefore, MDX Studio in Profile mode executes query twice, once on cold caches and once on warm caches, and displays both hierarchical traces and perfmon stats for both. It also computes the ratio of time spent on cold caches and ratio spent on warm caches (sometimes this can serve as first approximation of SE vs. FE split, but more accurate calculation would be available in the next version of MDX Studio). For example here is how it looks for the following query:

```
SELECT [Measures].MEMBERS ON 0 FROM [Adventure Works]
```

`Cold cache execution`

```
Time              : 671 ms
Calc covers       : 254
Cells calculated  : 3734
Sonar subcubes    : 89
SE queries        : 200
Cache hits        : 146
Cache misses      : 57
Cache inserts     : 21
Cache lookups     : 203
Memory Usage KB   : 5108
```

`Warm cache execution`

```
Time              : 46 ms
Calc covers       : 30
Cells calculated  : 33
Sonar subcubes    : 1
SE queries        : 8
Cache hits        : 8
Cache misses      : 0
Cache inserts     : 0
Cache lookups     : 8
Memory Usage KB   : 0
```

```
Percent cold caches    :93.14 %
Percent warm caches    :6.86 %
```

In order to get accurate timing for the “Cold cache execution”, MDX Studio does couple of things. First, and obvious one, it clears all the caches. But this by itself is not enough. The problem is that ClearCache command also resets precomputed static results of MDX Script. They will be recalculated when next query executes, but we really don’t want to include time for MDX Script execution in the query execution times. Therefore, MDX Studio runs empty query first, just to make sure that MDX Script has executed.

Profiling is an important performance tuning tool, but it also can help to find semantic problems with MDX query. Let’s consider the following example – we want to show top 10 products by their sales. The following query is supposed to provide an answer:

```
SELECT
  [Measures].[Internet Sales Amount] ON 0
 ,TopCount
  (
    [Product].[Product].[Product].MEMBERS
   ,10
   ,[Measures].CurrentMember
  ) ON 1
FROM [Adventure Works];
```

Of course, seasoned MDX practitioner will immediately see the problem with the above query, but for someone less experienced, the problem might not be particularly obvious. Let’s profile this query and look at the hierarchical trace:

[Image: image](http://www.mosha.com/msolap/images/mdxstudio_profile_topcount.png)

Now it is obvious to anybody looking at this picture, that there is something wrong here. We would expect to see querying the Internet_Sales_200X partitions, since we wanted to see products by sales, but why there is querying of Reseller_Sales_200X partitions, we didn’t ask anything in the query about Reseller Sales. Since these Reseller_Sales partitions show up under “Calculate axes” group of events, we know that there is something wrong with MDX defining the axes. Indeed, the expression

```
TopCount([Product].[Product].[Product].MEMBERS ,10 ,[Measures].CurrentMember)
```

is the problem here. It uses [Measures].CurrentMember as criteria of TopCount, but in MDX axes are computed independently of each other, so it doesn’t matter that we have [Internet Sales Amount] on columns, the TopCount is computed in the context of the default measure, which we now suspect must be from the Reseller Sales measure group. Indeed, if we start “Debug” mode in the MDX Studio, and navigate to [Measures].CurrentMember expression in the parse tree – we will see that it resolves to [Measures].[Reseller Sales]. Therefore changing query to

```
SELECT
  [Measures].[Internet Sales Amount] ON 0
 ,TopCount
  (
    [Product].[Product].[Product].MEMBERS
   ,10
   ,[Measures].[Internet Sales Amount]
  ) ON 1
FROM [Adventure Works];
```

fixes the problem, which again can be verified in the hierarchical trace window.

---

## Mosha’s blog in other languages

_Published 2008-09-25 22:03_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/25/mosha-s-blog-in-other-languages.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/25/mosha-s-blog-in-other-languages.aspx))_

Apparently some people find my blog useful enough to bother to translate it into other languages. Two sites in particular behaved nicely and asked my permission. So if you find it easier to read Japanese or Russian rather than English, the following resources could be helpful:

#### Japanese

PASSJ 長崎友嘉 Blog (SQL Server の BI をテーマにします) - [http://blogs.sqlpassj.org/nagasaki/](http://blogs.sqlpassj.org/nagasaki/)

This site is hosted at PASSJ – Professional Association for SQL Server Japan, by Tomoyoshi Nagasaki and is dedicated to SQL BI. There are plenty of translations and original articles there. I was honored to have special section dedicated just to translations of my blog at [http://blogs.sqlpassj.org/nagasaki/category/558.aspx](http://blogs.sqlpassj.org/nagasaki/category/558.aspx)

#### Russian

Infology.ru - [http://www.infology.ru/](http://www.infology.ru/)

This is project of Konstantin Lissianski and Andrei Pivovarov, site dedicated to data warehousing, business analytics, OLAP and CRM. It has very wide collection of mostly translated and also some original material. Again, I was honored to have translations of my blog featured on this site at [http://www.infology.ru/category/author/pasumansky/](http://www.infology.ru/category/author/pasumansky/) alongside with translations from Ralph Kimball, Bill Inmon, Nigel Pendse and Curt Monash.

There are translations to other languages too, but since they didn’t ask my permission, I will not link to them.

Interestingly, the [Optimizing Count(Filter(...)) expressions in MDX](#optimizing-countfilter-expressions-in-mdx) blog turned out to be most popular, as it got translated into most number of languages.

---

## Displaying duration values – MDX expressions in FORMAT_STRING

_Published 2008-09-26 21:01 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/09/26/displaying-duration-values-mdx-expressions-in-format-string.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/09/26/displaying-duration-values-mdx-expressions-in-format-string.aspx))_

Suppose you have a calculation (or even a real measure) which returns elapsed time or duration. We want to present it to the user as such, i.e. break into hours, minutes and seconds. This sounds easy enough, we would just use appropriate FORMAT_STRING. If we read [documentation](http://msdn.microsoft.com/en-us/library/ms146084.aspx), we quickly find that by using ‘hh’ for hours, ‘mm’ for minutes and ‘ss’ for seconds, we can have ‘hh:mm:ss’ formatting, i.e.

```
with member measures.delta as 0.14159
 ,format_string = 'hh:mm:ss'
select {measures.delta} on 0
from [Adventure Works]
```

will produce ‘03:23:53’ result. This works great, but if duration is greater than one day, we need to include number of days elapsed as well. So it may look like the format string ‘d “days” hh:mm:ss’ would work, but there are few problems with using ‘d’ inside format string. It is supposed to give the day of the month, therefore it can not work for more than 31 days, and it has other undesired effects on durations – like returning 31 for values between 0 and 1, and 30 for values between 1 and 2. So we need better solution. And the solution is to use real MDX expression to build FORMAT_STRING calculation property.

I discovered that even [some](http://www.sql.ru/forum/actualthread.aspx?bid=26&tid=595408&hl=#6189150) of the [advanced](http://www.sql.ru/forum/actualthread.aspx?bid=26&tid=595408&hl=#6190178) MDX users were surprised that MDX expressions can be used with FORMAT_STRING. Certainly, everybody knows that it is possible to use MDX expressions for other calculations properties, like BACK_COLOR – there is whole chapter dedicated to it in my “[Fast Track to MDX](http://www.amazon.com/Fast-Track-MDX-Mark-Whitehorn/dp/1846281741/)” book, or even more exotic ones, like LANGUAGE – see this [blog](#formatting-currency-values-in-mdx) for example. But there are no examples of using MDX expressions in the most popular and widely used calculation property – FORMAT_STRING. (Perhaps the reason for that in AS2000 it was not possible, but it certainly is possible according to OLEDB for OLAP spec, and both AS2005 and AS2008 fully support it).

So in our case one way to write such expression would be

```
with member measures.delta as 3.14159
 ,format_string
   =
    IIF(
      measures.delta < 1
     ,'d "days" hh:mm:ss'
     ,'"' + cstr(int(measures.delta)) + ' days" hh:mm:ss')
select {measures.delta} on 0
from [Adventure Works]
```

And we get expected result of ‘3 days 03:23:53’ as a result.

---

## Big announcement coming at MS BI Conference

_Published 2008-10-03 13:51_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/03/big-announcement-coming-at-ms-bi-conference.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/03/big-announcement-coming-at-ms-bi-conference.aspx))_

It isn’t news anymore that there is going to be big announcement during MS BI Conference next week. The signs of it show up in the [session descriptions](http://www.msbiconference.com/pages/tracksandsessions.aspx) – like in this one “_This session will describe and detail some important announcements that will be made during the BI conference_”, and members of the product team dropped hints in their blogs – like in [Ashvini Sharma’s blog](http://blogs.msdn.com/ashvinis/archive/2008/09/09/big-news-at-the-bi-conference-are-you-coming.aspx). I especially liked his recollection of OLAP Services 7.0 announcement back in 1997 – “_I remember a conference back in the 7.0 days when we introduced OLAP Services and someone from the audience hurried outside to make a phone call. I overheard him saying "You need to see this... it's going to be big!_”. Well folks, we get big things like that once a decade, and time is up now. The announcement will be made during Ted Kummert and Tom Casey keynotes Monday morning, but to get the details (at least the details which product team is ready to talk about now), come to Amir’s [session CL211 on Tuesday at 2:45PM](http://www.msbiconference.com/pages/Sessiondetails.aspx?sid=468). Of course, this material will be repeated, enhanced, rehashed etc many times later as well, but this is your chance to be in the historic moment – comparable (if not exceeding) to unraveling of the OLAP Services 7.0. I will be there, hope you can make it too. Trust me, you won’t regret it, this is your chance to tell your grandchildren “I was there when Microsoft for the first time ever talked about …”, and Amir is one of the best technical speakers (maybe second best after Steve Jobs).

What the announcement will be about ? Well, of course, I am not going to tell now ! There are already [speculations](http://sqlblog.com/blogs/marco_russo/archive/2008/09/22/self-service-business-intelligence.aspx) going on in blogosphere, but in three more days everybody will know what’s going to happen. See you there !

---

## The big news from MS BI Conference are out

_Published 2008-10-06 12:08_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/06/the-big-news-from-ms-bi-conference-are-out.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/06/the-big-news-from-ms-bi-conference-are-out.aspx))_

So there were two sets of announcements just made during Ted Kummert keynote.

1\. Project “Madison” – Share-nothing MPP scale-out version of SQL Server, powered by DATAllegro technology. We saw live demo of 24 instances running 150 TB data warehouse, returning queries into Reporting Services in seconds. This is great news, but everybody probably could predict that this is going to happen sooner or later after DATAllegro acquisition was announced. Well, it is sooner rather than later.

2\. SQL Server “Kilimanjaro” to be released in first half of 2010, driven by project “Gemini” technology. This is the big big news I referred to [earlier](#big-announcement-coming-at-ms-bi-conference). While Ted in his presentation and Donald during the demo were focused on the Self-Service part of it, I want to put attention to the technology powering it. Just repeating what Ted and Donald said: This is **Analysis Services using column-oriented and in-memory technologies** running inside Excel (first demo) and in SharePoint (second demo). This is what allows loading of all these tens millions of rows into Excel and fully manipulating them in split seconds, building pivot table on the fly, infering data relationships etc etc. As Ted said, the work on this project has been ongoing for quite some time now, way before SQL 2008 shipped, and this is first public showing of the technology. Much more details coming during [this session](http://www.msbiconference.com/pages/Sessiondetails.aspx?sid=468) – don’t miss it tomorrow !

**Update:**

Some more coverage here:

Richard Tkachuk: [http://blogs.msdn.com/sqlcat/archive/2008/10/06/project-gemini-building-models-and-analysing-data-from-excel.aspx](http://blogs.msdn.com/sqlcat/archive/2008/10/06/project-gemini-building-models-and-analysing-data-from-excel.aspx)

Marco Russo: [http://sqlblog.com/blogs/marco_russo/archive/2008/10/06/microsoft-bi-conference-2008-announcements-on-stage.aspx](http://sqlblog.com/blogs/marco_russo/archive/2008/10/06/microsoft-bi-conference-2008-announcements-on-stage.aspx)

---

## So what is exactly “Project Gemini”

_Published 2008-10-06 14:44_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/06/so-what-is-exactly-project-gemini.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/06/so-what-is-exactly-project-gemini.aspx))_

In the couple of hours since the announcement here at MS BI conference, I talked with few people already and saw few threads and comments in the Web, and (as expected), there is plenty of confusion about what “Project Gemini” is and isn’t etc. Here are the facts:

1\. Project Gemini is the Analysis Services

2\. It is next version of Analysis Services, which will ship before SQL11, as part of SQL Server “Kilimanjaro”

3\. It uses column oriented processing and in memory storage as core technological principals

Out of all coverage on the Web, that I saw so far – the best explanation comes from Doug Henschen article “[Microsoft Will Bow In-Memory Analysis, Appliance-Ready Database in 2010](http://www.intelligententerprise.com/channels/business_intelligence/showArticle.jhtml?articleID=210700171)” in Intelligence Enterprise. Here is the key quote from this article:

> _“It's essentially another storage mode for Microsoft SQL Server Analysis Services with access via MDX, so existing applications will be able to take advantage of the performance enhancements”_

Just to repeat it in other words: Existing applications that work today with Analysis Services through XMLA and MDX will be able to work with Gemini, because Gemini **is** Analysis Services. In fact, in “SQL 2008 and beyond” session today, Thierry demonstrated how Report Builder worked with Gemini seamlessly. And because column oriented (and in-memory) are used as a foundation of storage engine, the performance and scalability by data volumes is much better.

To read more about column oriented processing: [http://www.dbms2.com/category/database-theory-practice/columnar-database-management/](http://www.dbms2.com/category/database-theory-practice/columnar-database-management/)

To read more about in-memory databases: [http://www.dbms2.com/category/memory-centric-data-management/in-memory-dbms/](http://www.dbms2.com/category/memory-centric-data-management/in-memory-dbms/)

---

## Watch announcements from MS BI Conference in video recording

_Published 2008-10-06 22:27_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/06/watch-announcements-from-ms-bi-conference-in-video-recording.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/06/watch-announcements-from-ms-bi-conference-in-video-recording.aspx))_

Hopefully last live blog post for today :) I keep getting constant stream of questions about both project Madison and Gemini. The Ted Kummert keynote where both announcements were made was recorded and can be viewed online – hopefully this will get many questions answered about both announcements.

Steven Elop & Ted Kummert keynote recording: [Low](http://wm.istreamplanet.com/customers/ms/100_ms_biconf_081006.asx) [Medium](http://wm.istreamplanet.com/customers/ms/300_ms_biconf_081006.asx) [High](http://wm.istreamplanet.com/customers/ms/750_ms_biconf_081006.asx)

For project Madison (DATAllegro, scale out DW) - scroll to 1 hour 4 minutes

For project Gemini and SQL Kilimanjaro release (self-service BI, column oriented, in memory) – scroll to 1 hour 16 minutes and enjoy “Fairy Tale” story and Donald’s demo. “Fairy Tale” is great, by the way – it is pretty funny but it resonates extremely well with anybody who has been doing real BI projects.

---

## MS BI Conference 2008 is over

_Published 2008-10-08 19:10_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/08/ms-bi-conference-2008-is-over.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/08/ms-bi-conference-2008-is-over.aspx))_

The conference is over, and I am back home. Of course unlike some [other folks](http://blogs.conchango.com/mickhorne/archive/2008/10/06/soiled-briefs-from-seattle-part-1.aspx) who will spend 11 hours flying over Atlantic to get home, I only spent 11 minutes driving over the Lake Washington. Well, it’s time to reflect on the conference, here are some of my thoughts:

1\. No doubt, [Project Gemini](#so-what-is-exactly-project-gemini) was the main focus and center of the conference. I was overhearing people talking about it all the time - in the hallways, on escalators, during lunch etc. Both mainstream and blogosphere had plenty of coverage too. Pretty much everybody who stopped to have a chat with me talked about Gemini. I think I have heard the full specter of opinions, from absolute excitement and “ship it now” comments to full dismissal and “you are going to create spreadmart hell” comments (even though Gemini claims completely the opposite – solve the spreadmart hell). Anyway, I think we need some more time for dust to settle. One thing that everybody seems to agree is that underlying technology is very powerful (even though there were almost no details shared on this technology). Amir’s presentation yesterday was fantastic, especially since he pretty much had to repeat the same demo steps as in the keynote (but with 100 million rows instead of 20 million – yet performance was exactly the same – instantaneous). Unfortunately, his presentation won’t be available online, but in 6 weeks everybody will get it on DVD. I am curious to see response from analysts, there were quite a few in the conference, especially from Nigel Pendse.

2\. The technical content was much better this year than during last year BI conference. Pretty much every session I attended was great. The level of content was on par or sometimes even better than what we usually get in PASS and TechEd. (I didn’t go to any session in the “Business Value” track, nor to keynotes except for the first one – I heard not so great opinions about those). But the experience with chalk talks was horrible. The rooms were way too small, and people lined up well in advance to get into chalk talk they wanted, but many of them were not able to, the doors were closed when capacity got filled. I really felt sorry for people who spent lots of money and traveled from far away only to not being able to attend the session they wanted. Of course, all these sessions were recorded, but the whole point of attending the conference is to get into live presentations. So I didn’t even try to get into any of these chalk talks in order to get other people better chance.

3\. Big thanks for all the people with whom I got a chance to chat. It felt great to get all the “thanks – I read your blog” comments. Correlating number of hits in my blog and number of people with whom I talked – I think I now pretty much know every reader of my blog by name :)

4\. On a more negative side, my chalk talk about MDX Studio today didn’t go well at all. It must have been one of the worst presentations I ever did. People started to take seats in the room an hour before the time, and 30 minutes before the session the room was already completely full. I became very nervous, because I when I saw it – I was afraid that the sessions might not live up to the expectations (after all, people skipped another session just to get seat on mine), and this is exactly what happened. On top of it, the screen in the room was very small, and most people couldn’t even see anything on it, which, of course, didn’t help the session which spent almost all the time in demos. So, while the overall evaluation score for the session was OK and above average, I got some of the comments like “worst session in the conference” :( I apologize for that.

---

## Screencast of “MDX Studio to the rescue” presentation

_Published 2008-10-11 14:50 · Tags: mdx studio_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/11/screencast-of-mdx-studio-to-the-rescue-presentation.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/11/screencast-of-mdx-studio-to-the-rescue-presentation.aspx))_

During MS BI Conference 2008 I had a presentation called “Got MDX problems ? MDX Studio to the rescue !”. Given how the theme of self-service BI has been in the center of the conference, I decided to apply some self-service BI to analyze the performance of the presentation. The conference website provided all the evaluation data through Excel Services running in Sharepoint, but as a true self-service power user, I immediately exported all the data to Excel to do all the analysis on my machine. Fortunately, even with 3000 participants, 120 sessions and 8 questions in each evaluation form – the total number of rows was well within today’s Excel abilities to handle, so I didn’t need to install Gemini to deal with millions of rows yet. The overall score was 3.94 (out of 5), barely above median at 3.87. By this overall score my session ranked at mediocre 50 out of 120. Slicing data by individual question, and comparing it to the rest of the sessions, I got some insights. The good news were that I did really well in what I considered the most important question in the evaluation: “How applicable/relevant was the content of this session to the requirements of your job”. Here, my session ranked 10th with score of 4.45. It scored even better in the “How knowledgeable was the speaker on the subject” – rank 9 with score of 4.68. But what pulled the total numbers down was “How effective was the speaker in presenting the information”. Here I ranked 86th with score of 3.64, below both median and average.

[Image: image](http://www.mosha.com/msolap/images/ct16_evaluations.png)

|  | Overall | Speaker was knowledgeable | Content applicable to the job | Speaker presented effectively |
|---|---|---|---|---|
| Highest | 4.79 | 4.88 | 5.00 | 4.75 |
| MDX Studio | 3.94 | 4.68 | 4.45 | 3.64 |
| Median | 3.87 | 4.33 | 4.00 | 3.9 |
| Avg | 3.80 | 4.23 | 3.90 | 3.83 |
| Lowest | 2.61 | 2.5 | 2.33 | 2.7 |
| Rank | 50 | 9 | 10 | 86 |
| Percentile | 42.37% | 7.63% | 8.47% | 72.88% |
| Percent below | 57.63% | 92.37% | 91.53% | 27.12% |

So the conclusion is that the content was very valuable and useful, and I had all the knowledge, but clearly had a problem with presenting this content and knowledge effectively. Now I needed to drill down into that area – so I went over all the comments trying to correlate them with this low score. This revealed 3 areas that appeared repeatedly through the comments:

1\. Some people were not able to make it to the session because the room was too small, and and filled to capacity well before the session started. Few of these people filled the evaluation forms giving low satisfaction scores. So while I feel it is a little unfair to score the session that one didn’t attend, but on the other hand I totally understand their frustration, and they didn’t have any other mechanism to give feedback other than filling the evaluation forms.

2\. By far the biggest complaint was that the computer screen in the room was too small, and it was difficult or impossible to see what was on it. Pretty much everybody gave this feedback – even people who gave me high scores. And same sentiment was repeated again and again in the comments section of my blog as well.

3\. Lastly, I did not speak very clearly, so few people struggled not only to see what was on the screen, but also to understand what I was saying.

OK, now I understood the root cause of the problem. But this isn’t enough, with all the talk about “Actionable BI”, the real value will come from taking the corrective action. But how can I correct the three problems outlined above ? I cannot go back in time and change the room and the screen, of course, but what I decided to do was to record screencast of some of the less trivial operations in MDX Studio and publish it. The presentation had 4 parts for it, representing MDX development cycle:

Development –> Debugging –> Profiling –> Optimizing

I choose to do the Debugging portion, and instead of speaking – put notes on the screen (point 3 addressed!). The resulting recording took 7 minutes, showed 2 most interesting examples of debugging from the session, multiple debug watches, coordinate overwrites etc.

The only problem is that 7 minutes took almost 1 GBs in raw AVI file – and I don’t know place where I could host it. Uploading both to MSN video soapbox and to youtube produced such a low quality that it was impossible to see. So I compressed into WMV format, which is somewhat blurry, but still can be followed through, and uploaded to skydrive. Perhaps someone may have a better idea how to publish higher quality screencast on the web.

Link: [MDX Studio Debug Screencast](http://cid-74f04d1ea28ece4e.skydrive.live.com/self.aspx/MDXStudioScreencast/mdxstudio%7C_debug.wmv) (29.2 MBs)

The queries used in the screencast:

1\.

```
WITH
  MEMBER Measures.[Total Number Of Products] AS
    Count(
      Descendants(
        [Product].[Product Categories].CurrentMember
       ,[Product].[Product Categories].[Product]))
  MEMBER Measures.[Number Of Sold Products Increasing] AS
    Count(
      Filter(
        NonEmpty(
          Descendants(
             [Product].[Product Categories].CurrentMember
            ,[Product].[Product Categories].[Product])
         ,[Measures].[Internet Sales Amount])
       ,
            ([Date].[Calendar].CurrentMember ,[Measures].[Internet Sales Amount])
          - ([Date].[Calendar].PrevMember    ,[Measures].[Internet Sales Amount])
        > 0
      )
    )
SELECT
  { [Measures].[Total Number Of Products] ,[Measures].[Number Of Sold Products Increasing]} ON 0
 ,[Date].[Calendar].[Month].MEMBERS ON 1
FROM [Adventure Works];
```

2\.

```
WITH MEMBER [Measures].YOY AS
  [Measures].[Sales Amount] - ([Measures].[Sales Amount], [Date].[Calendar Year].PrevMember)
SELECT [Measures].YOY ON COLUMNS
, [Date].[Calendar Quarter].[Calendar Quarter].MEMBERS ON ROWS
FROM [Adventure Works]
```

---

## Get most out of partition slices

_Published 2008-10-14 00:36 · Tags: performance, mdx, ssas_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/14/get-most-out-of-partition-slices.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/14/get-most-out-of-partition-slices.aspx))_

Setting partition slice has always been an important optimization technique in Analysis Services. Every presentation talked about it and every whitepaper mentioned it, for example the [Microsoft SQL Server 2000 Analysis Services Performance Guide](http://www.microsoft.com/technet/prodtechnol/sql/2000/maintain/ansvcspg.mspx) contains a chapter appropriately named “Define the Data Slice for Each Partition”, here is a quote from it:

> _“If the data slice value for a partition is set properly, Analysis Services can quickly eliminate irrelevant partitions from the query processing and significantly reduce the amount of physical I/O and processor time needed for many queries issued against MOLAP and HOLAP partitions \<skip>_
>
> _Caution: Creating a partition without setting the data slice is not a good practice, and can result in considerable overhead being added to the system (artificially increasing response times). Without the data slice, Analysis Services cannot limit a query to the appropriate partitions and must scan each partition even if zero cells will be returned._
>
> _The data slice enables Analysis Services to determine which partitions contain data relevant to the query”_

However, after AS2005 was released, there was a new tip making it into presentations - “For MOLAP partitions no need to specify slice property, it is detected automatically”. Even though I briefly debunked it before [here](#notes-about-notes-from-microsoft-bi-conference), this rumor just kept popping up, and it even made it as far as official “[OLAP Design Best Practices for Analysis Services 2005](http://www.microsoft.com/technet/prodtechnol/sql/bestpractice/olapdbpssas2005.mspx)” document – here is the quote:

> _“For MOLAP partitions, you do not have to specify the slice because the server will be able to figure out the relevant partitions after the data has been processed”_

Even worse, the [official documentation](http://msdn.microsoft.com/en-us/library/ms174764(SQL.90).aspx) on data slices goes as far as stating:

> “_Data slices are applicable only to objects that use the ROLAP storage mode”_

But this is completely not true, and many people already discovered it. This Jesse Orosz’s [blog entry](http://jesseorosz.spaces.live.com/blog/cns!E322FD91218E57CF!304.entry) has great description of 4 reasons why setting partition slice in MOLAP is important. In my blog I want to focus on #3 from his list – automatic slice detection is not perfect.

Here is how automatic slice detection works – during building indexes for the partition, for every attribute it determines the minimum and maximum data id values in this attribute (for more detailed explanation see section “Partition Slice” in the [Microsoft SQL Server 2005 Analysis Services book](http://www.amazon.com/Microsoft-Server-2005-Analysis-Services/dp/0672327821), page 355). It is possible to discover what values exactly Analysis Services detected, either doing it hard way as described [here](http://www.ssas-info.com/analysis-services-faq/29-mgmt/289-how-to-find-slice-values-that-analysis-services-assigned-partition-dimensions), or doing it easy way as described [here](http://cwebbbi.spaces.live.com/Blog/cns!7B84B0F2C239489A!1478.entry). In either case, it is clear, that since slice autodetection operates with ranges of data ids, it is totally possible that partition which contains only two attribute members, but one with the lowest possible data id (2), and another one with highest possible data id, and as a result the range will cover all possible values, i.e. will be useless.

On the other hand, if for certain attribute the data in partition contains only single value of member’s data id, then the range will be very effective – since such a range will be equivalent to slice on a single member.

So this must be the root of all the confusion in documentation and in whitepapers. Prior to AS2005, partition slice could have only been a single member. And specifying partition slice of a single member is really not necessary in MOLAP, since it will always be automatically discovered by autoslice (well, except for other 3 reasons that Jesse lists in his blog). But starting with AS2005, it is possible to specify MDX sets for partition slice, and that’s exactly the case where setting partition slice manually makes sense.

Analysis Services Stored Procedures Project on Codeplex features [PartitionHealthCheck](http://www.codeplex.com/ASStoredProcedures/Wiki/View.aspx?title=PartitionHealthCheck) function, which shows the overlaps in data id ranges between partitions, but it is no clear what action the user can take when he discovers that the autodetected ranges are not optimal. User doesn’t have direct control over assignments of data ids to dimension members. What this blog entry is going to explore is how to avoid relying on autoslice altogether, and put the precise control over partition slices into the hands of the user.

#### Almost related attributes

First scenario to consider is what I call “almost related attributes”. I.e. we have attributes, which are not truly related to each other, but, on the other hand are not completely unrelated. Examples of such attributes are Zip code to State – it is almost many to one, but sometimes there are Zip codes which cross State boundaries. Another example is Week to Year. Year mostly contains 52 weeks, but the weeks at the beginning and end of year can cross to previous or next year.

Let’s use Adventure Works 2008 as our sample database. We have ‘Calendar Year’ and ‘Calendar Week’ attributes. Let’s first query for specific Calendar Year:

```
SELECT
  [Measures].[Reseller Sales Amount] ON 0
FROM [Adventure Works]
WHERE
  [Date].[Calendar Year].[Calendar Year].[CY 2004];
```

Running this query under [Hierarchical Profiler](#hierarchical-trace-profiling-with-mdx-studio) of [MDX Studio](http://www.mdxstudio.com) shows that only one partition – Reseller_Sales_2004 – was read for that query. This is because that partition contains data just for year 2004, and therefore the automatic slice detection worked just fine. But let’s query for a specific week in 2004:

```
SELECT
  [Measures].[Reseller Sales Amount] ON 0
FROM [Adventure Works]
WHERE
  [Date].[Calendar Week].&[17]&[2004];
```

Of course, we would like again to read just 2004 partition, but this time profiler shows that also partitions Reseller_Sales_2002 and Reseller_Sales_2003 were touched. This is pretty bad, this week 17 of 2004 is well inside year 2004 with no hope of crossing into 2003, let alone 2002 !

So why did automatic slice detection did such a poor job here. To answer this question, let’s look at data id values for the Calendar Week attribute:

```
WITH MEMBER [Measures].CalendarWeekDataID AS
  DataId([Date].[Calendar Week].CurrentMember)
 ,CAPTION = 'Data ID of Calendar Week'
SELECT [Measures].[CalendarWeekDataID] ON 0
, [Date].[Calendar Week].[Calendar Week] ON 1
FROM [Adventure Works];
```

This query shows the data id for every calendar week, and the problem is now obvious. The calendar weeks don’t have nice ordering by the years, instead first we get Week 1 of years 2002, 2003 and 2004 (this week didn’t exist in 2001), then Week 2 for these years etc. No wonder the range of data ids for calendar week, included week 17 of 2004 also in 2003 and 2002. We could fix the Calendar Week attribute, but we would still be at the mercy of Analysis Services about how it decides to assign data ids. Instead, we can explicitly set the slice on every partition in the ‘Reseller Sales’ measure group.

And what is better way to build this slice if not by using another MDX query !

```
WITH
  SET WeeksIn2004 AS
    Exists(
       [Date].[Calendar Week].[Calendar Week].MEMBERS
      ,[Date].[Calendar Year].[Calendar Year].[CY 2004])
  MEMBER [Measures].PartitionSlice AS
   "{" +
   Generate(
     WeeksIn2004 AS itr,
         [Date].[Calendar Week].CurrentMember.UniqueName
       + IIF(itr.CurrentOrdinal = WeeksIn2004.Count, "", ","))
   + "}"
SELECT [Measures].PartitionSlice ON 0
FROM [Adventure Works]
```

This returns long string representing MDX set with all the weeks in 2004. We just need to make sure that the resulting string is XML’ized, i.e. ‘&’ is replaced with ‘&amp;’ if it is to be pasted directly into XMLA script for ALTER partition, and we are good to go.

When we apply this procedure to every partition, rerunning the query

```
SELECT
  [Measures].[Reseller Sales Amount] ON 0
FROM [Adventure Works]
WHERE
  [Date].[Calendar Week].&[17]&[2004];
```

Now only touches 2004 partition.

#### Related attributes

So far we considered “almost related attributes”, as for truly related attributes one may think there is no problem. But in fact, in Adventure Works 2008, Calendar Week 2004 is defined as related to Calendar Year. So why when we sliced on [Date].[Calendar Week].&[17]&[2004] it didn’t decode the year ? If we run coordinate decoding in MDX Studio, it does properly show ‘CY 2004’ being decoded. The problem here lies in the fact that FE does coordinate decoding lazily, only if it really needs to. This makes sense – otherwise there will be a lot of time spent decoding attributes that nobody needs. So in our query, FE noticed that there were no calculations looking at Calendar Year’s CurrentMember, and it left it non decoded, as showed by verbose data in profiler in MDX Studio:

```
Dimension 9 [Date] (0 0 0 0 0 0 0 0 0 0 52 0 0 0 0 0 0 0 0 0 0)

[Calendar Week]:[Week 17 CY 2004]
[Calendar Year]:0
```

But in this case, it looks like SE could benefit from attribute decoding on query subcube – this could be useful performance optimization.

#### What about multiple attributes

We now successfully dealt with Calendar Week attribute, but Date dimension contains plenty of other attributes. If their Data IDs are as messed up as with Calendar Week – we need to do something about them. Unfortunately here we run into unintentional, yet very unfortunate limitation of Analysis Services. It is impossible to set partition slice by multiple attributes if at least one of them is a set and not a single member (which is the only useful case for us !). This limitation stems from unfortunate combination of few different factors:

1\. Sets used in partition slice have to comply with limitations of SetToStr(…, CONSTRAINED) (see [documentation](http://msdn.microsoft.com/en-us/library/microsoft.analysisservices.partition.slice(ide).aspx)). There is a good reason for that – partition slices are computed when cube is not really ready for querying, so putting just any MDX set could trigger FE wanting to get data from the cube, which is not yet ready with unpredictable results.

2\. SetToStr(…, CONSTRAINED) doesn’t allow crossjoin of sets using neither CrossJoin function, nor \* operator, no tuple-like form – i.e. it is not possible to specify crossjoin

3\. While it is possible to specify set of tuples for SetToStr(…, CONSTRAINED), it still doesn’t help, since FE is not capable of building a subcube out of set of tuples (instead it immediatelly resorts to dreaded arbitrary shaped form).

It would be useful if any one of these limitations was relaxed – because it would enable true great control over partition slices in non-trivial cubes.

---

## Score another point for XMLA and MDX

_Published 2008-10-14 10:21 · Tags: xmla_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/14/score-another-point-for-xmla-and-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/14/score-another-point-for-xmla-and-mdx.aspx))_

While some people are wondering whether ‘[XMLA is dead](http://andrewwiles.spaces.live.com/blog/cns!43141EE7B38A8A7A!199.entry)’ and call to ‘[Resurrect the XMLA Council](http://cwebbbi.spaces.live.com/blog/cns!7B84B0F2C239489A!1294.entry)’, the reality in the field is quite different. There are, of course, plenty of XMLA clients, and new ones being born – the server side, XMLA providers also gain numbers. Today open-source OLAP server Palo [announced](http://www.jedox.com/en/news/News/Palo_Open_Source_OLAP_Server_now_supports_MDX_and_Excel_Pivot_Tables.html) support for XMLA and MDX.

Actually, they announced even more – also support for OLEDB for OLAP (which is where XMLA came from). Of course, the biggest driver seems to be compatibility with Excel PivotTables, but whatever is driving it, it should be pretty clear to everyone, that XMLA is not dead, it is alive and well, even though there were no changes in the standard since 2003 – maybe it means we did such a good job on the standard, that XMLA 1.1 is enough for everything :)

---

## Optimizing MDX aggregation functions

_Published 2008-10-22 13:32 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/22/optimizing-mdx-aggregation-functions.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/22/optimizing-mdx-aggregation-functions.aspx))_

One of the most significant changes in Analysis Services 2008 was improving performance of MDX queries and calculations. In particular, query optimizer can choose block (a.k.a. subspace) computation mode in query plan more often than in AS2005, and usually using block/subspace computation mode brings performance orders of magnitude better than without it. However, even in AS2008, query optimizer is not always capable of using block mode. The “[Performance Improvements for MDX in SQL Server 2008 Analysis Services](http://msdn.microsoft.com/en-us/library/bb934106.aspx)” whitepaper documents which MDX constructs are optimized and which not, and [MDX Studio](http://www.mdxstudio.com) automates process of analyzing MDX and figuring out which fragments are not optimized, and offers advice how to optimize them. In this article we will cover techniques related to the optimization of aggregation functions in MDX, i.e. Sum, Min, Max, Aggregate and (in AS2008) Avg. All examples were done on AS2008 version of Adventure Works (some of these techniques will work with AS2005, but others won’t).

#### 1\. Aggregating over Filter

Scenario: We want to compute average sales for the products which increased its sales since same date last month. The normal approach is to use Filter function to determine which products grew their sales, and then apply Avg to the resulting set. Now applying this to every day in the Year 2003, we will get

```
WITH
  MEMBER [Measures].AvgGrowingProducts AS
    Avg
    (
      Filter
      (
        [Product].[Product].[Product].MEMBERS
       ,[Measures].[Sales Amount] > ([Measures].[Sales Amount],ParallelPeriod([Date].[Calendar].[Month]))
      )
     ,[Measures].[Sales Amount]
    )
SELECT
  [Measures].AvgGrowingProducts ON 0
 ,Descendants
  (
    [Date].[Calendar].[Calendar Year].&[2003]
   ,[Date].[Calendar].[Date]
  ) ON 1
FROM [Adventure Works];
```

Running this query took more than 7 seconds on my laptop, and the culprit is clear from the perfmon counters – there were 295011 cells calculated – this is a sign of cell-by-cell iterations as opposed to working in the block mode. And if we run “Analyze” function of MDX Studio, it will tell us why this is happening: Function ‘Filter’ was used inside aggregation function – this disables block mode. How do we get rid of Filter ? I actually has written about it before – in the “[Optimizing Count(Filter(...)) expressions in MDX](#optimizing-countfilter-expressions-in-mdx)” with respect to the Count function, but same technique can be applied to any aggregation function, including Avg (in AS2008). The idea is simple – even though Filter reduces the set of products, in order to compute the Filter in the first place, we really have to check sales of every single product, so we may as well just run Avg over all products, but with smart expression which will return NULL in case product should not be included – and since Avg ignores NULLs, this will work correctly. Here is how rewritten MDX will look like:

```
WITH
  MEMBER [Measures].Growth AS
    IIF
    (
      [Measures].[Sales Amount] > ([Measures].[Sales Amount] ,ParallelPeriod([Date].[Calendar].[Month]))
     ,[Measures].[Sales Amount]
     ,NULL
    )
   ,FORMAT_STRING = 'Currency'
  MEMBER [Measures].AvgGrowingProducts AS
    Avg
    (
      [Product].[Product].[Product].MEMBERS
     ,[Measures].Growth
    )
SELECT
  [Measures].AvgGrowingProducts ON 0
 ,Descendants
  (
    [Date].[Calendar].[Calendar Year].&[2003]
   ,[Date].[Calendar].[Date]
  ) ON 1
FROM [Adventure Works];
```

Now it executes in mere 200 ms, and number of cells calculated is 365 – exactly the same number as number of cells in the result – which is the best theoretical value we can get !

#### 2\. Aggregating over NonEmpty

Scenario: Compute average sales for all products. The solution is straightforward:

```
WITH
  MEMBER [Measures].AvgProductSales AS
    Avg
    (
      [Product].[Product].[Product].MEMBERS
     ,[Measures].[Sales Amount]
    )
SELECT
  [Measures].AvgProductSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

It is very efficient – only 100 ms and single SE query. But what if someone wants to optimize it even more ? Is this possible ? Poking with MDX Studio expression debugger, we can notice, that the sets over which Avg is run are pretty sparse. For example, on August 7, 2001 – there were only 3 products which had sales, the rest was empty. Year later, on August 7, 2002 there were only 5 products which sold. So, it might be tempting to add NonEmpty function over the products, in a hope to reduce the size of the set before it is fed to Avg:

```
WITH
  MEMBER [Measures].AvgProductSales AS
    Avg
    (
      NonEmpty
      (
        [Product].[Product].[Product].MEMBERS
       ,[Measures].[Sales Amount]
      )
     ,[Measures].[Sales Amount]
    )
SELECT
  [Measures].AvgProductSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

This turns out to be a big mistake. The execution time jumps 18-fold to 1 sec 796 ms, and the all the perfmon counters jump as well, with number of SE queries going to 1189 from 1. I have written about this [before](#mdx-nonempty-exists-and-evil-nonemptycrossjoin), but it is worthwhile to reiterate. Unfortunately, this kind of wrong advice “reduce the space with NonEmpty before applying computation” is a popular myth. I see it mentioned in various presentations, and it even shows up in otherwise good “[MDX Performance Hints](http://www.sqlserveranalysisservices.com/OLAPPapers/MDX%20Performance%20Hintsv2.htm)” document. The irony is that the tip which is supposed to improve performance, actually makes it worse. The reason here is twofold:

1\) Since NonEmpty is used inside calculated member, it will be computed every time this calculated member is invoked. No block mode. Each call to NonEmpty triggers at least one SE query. This is why we see so many SE queries in perfmon – one for every cell which uses AvgProductSales calculated member.

2\) The result of NonEmpty could be a set of any shape and form. It is very difficult for Avg to work with such unpredictable sets. In our example we got lucky, that since we only had single hierarchy inside NonEmpty – we didn’t end up with arbitrary shape set – otherwise performance would’ve been even worse.

So the guidance is to never use NonEmpty inside calculations, but it is OK to use NonEmpty while building axes or named sets – because then it will be only called once and not for every cell.

#### 3\. Aggregating over Union

Scenario: Running sum by day. Typical and very sensible approach to this problem is to call Sum over all the preceding days. Assuming that our calculation will only ever be called on Date attribute (this is easy to ensure with SCOPE assignment, but for simplicity I will put it here as regular calculated member):

```
WITH
  MEMBER [Measures].RunSales AS
    Sum
    (
      NULL : [Date].[Date].CurrentMember
     ,[Measures].[Sales Amount]
    )
SELECT
  [Measures].RunSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

This works OK – about 2 seconds execution time, and in block mode. We still want to optimize it. The common optimization technique for running sum is to do summation at higher grains whenever possible. I.e. instead of running over days, we would like to run over months until the current month, and only from there over the remaining days in this month. This approach makes a lot of sense, but the implementation should be done carefully. Let’s see what will happen if we modify the set to be union of months and days:

```
WITH
  MEMBER [Measures].RunSales AS
    Sum
    (
      Union
      (
        NULL : [Date].[Calendar].Parent.PrevMember
       ,
        [Date].[Calendar].FirstSibling : [Date].[Calendar].CurrentMember
      )
     ,[Measures].[Sales Amount]
    )
SELECT
  [Measures].RunSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

The results are disastrous ! The execution time rose above 3 seconds, but more alarmingly, both number of cells calculated and SE queries jumped to thousands. Why is that ? After all, if we read the official documentation, it says that Sum over Union is in fact optimized for block mode, but the results we see here clearly show the opposite. The root cause is a little bit deeper. It is true that Sum(Union()) is optimized, but one of the other conditions for aggregation functions to work optimally, is to have the input set in a good shape, i.e. not arbitrary shaped set. Our Union combines sets from different granularities, so we end up with the mixed grain set, which is classified as arbitrary shape. How can we fix it ? One way is to break single Sum into two Sum’s, each one over the set of uniform single grain, i.e.

```
WITH
  MEMBER [Measures].RunSales AS
      Sum
      (
        NULL : [Date].[Calendar].Parent.PrevMember
       ,[Measures].[Sales Amount]
      )
    +
      Sum
      (
        [Date].[Calendar].FirstSibling : [Date].[Calendar].CurrentMember
       ,[Measures].[Sales Amount]
      )
SELECT
  [Measures].RunSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

Now the results are great – the runtime is about 400 ms, and other stats look good too. It is possible to optimize it even further using techniques described in the “[Take advantage of FE caching to optimize MDX performance](#take-advantage-of-fe-caching-to-optimize-mdx-performance)” article. We notice that the first component of plus is the same for all days in the month, so we can take advantage of it by caching it at the first day and reusing for all other days as following:

```
WITH
  MEMBER [Measures].RunMonthSales AS
      Sum
      (
        NULL : [Date].[Calendar].CurrentMember
       ,[Measures].[Sales Amount]
      )
  MEMBER [Measures].RunSales AS
      ([Measures].RunMonthSales, [Date].[Calendar].Parent.PrevMember)
    +
      Sum
      (
        [Date].[Calendar].FirstSibling : [Date].[Calendar].CurrentMember
       ,[Measures].[Sales Amount]
      )
SELECT
  [Measures].RunSales ON 0
 ,[Date].[Date].[Date].MEMBERS ON 1
FROM [Adventure Works];
```

This gives better runtime of 280 ms, on bigger cubes the difference will be more significant.

#### 4\. Aggregating over Exists or CrossJoin ?

To be written when I get more time.

#### 5\. Aggregting over Descendants or EXISTING ?

To be written when I get more time.

---

## Optimizing order of sets in MDX crossjoins

_Published 2008-10-24 01:00 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/10/24/optimizing-order-of-sets-in-mdx-crossjoins.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/10/24/optimizing-order-of-sets-in-mdx-crossjoins.aspx))_

For scalar values a\*b is the same as b\*a. (although we saw that performance of these two could be different in MDX in “[Performance of multiplication in MDX](#performance-of-multiplication-in-mdx)” article). But if a and b are sets, then obviously results are different – since the order of tuples in the resulting set will be different. But does it matter if we were to perform some other operation on top of result, which wouldn’t depend on order of the tuples ? Semantically – the answer is no, but there could be a big difference in performance. Let’s take the following example:

```
WITH MEMBER [Measures].x AS
 Count(
   (
     [Customer].[City].[City]
    ,[Customer].[Gender].[Gender]
    ,[Customer].[Education].[Education]
    ,[Product].[Subcategory].[Subcategory]
    ,[Product].[Color].[Color]
    ,[Product].[Size].[Size]
   )
 )
SELECT x ON 0
FROM [Adventure Works]
```

This query runs in 78 ms – no problem. But if we do innocently looking change – move one set to another position -

```
WITH MEMBER [Measures].x AS
 Count(
   (
     [Customer].[City].[City]
    ,[Product].[Subcategory].[Subcategory]
    ,[Customer].[Gender].[Gender]
    ,[Customer].[Education].[Education]
    ,[Product].[Color].[Color]
    ,[Product].[Size].[Size]
   )
 )
SELECT x ON 0
FROM [Adventure Works]
```

Now this query takes 13 seconds, and also grabs significant memory. So what happened ? To understand this better, let’s go back to the first query and pay closer attention to what [MDX Studio](http://www.mdxstudio.com) told us about the execution. We notice, that in PerfMon tab, it reported that there were 2 autoexists, and also hierarchical profiler shows 2 NON EMPTY events (each one corresponding to autoexist operation). Why does it report 2 ? The query has just single crossjoin, so there should’ve been only 1 autoexist. What happens here is that crossjoin detects that the set that it needs to apply autoexists to, can be nicely split into two parts – first part related to Customer dimension, and second part to Product dimension. Then it can apply the following formula

JOIN( c1, c2, c3, p1, p2, p3 ) = CROSSJOIN( INNERJOIN(c1,c2,c3), INNERJOIN(p1,p2,p3) )

I.e. it can run inner join against each dimension table separately, and then do full cross join between results. Inner join against single dimension table is very efficient since even in worse case, we don’t need to go deeper than the dimension key to which all other attributes relate – so this isn’t going to take additional memory or much time.

However, in second case, the equation doesn’t hold anymore, since the order of dimensions inside crossjoin is mixed. So some other, much less efficient algorithm will be needed, probably loop join, with crossjoin now being pushed to the earlier stages. This is very inefficient and also going to take lots of additional memory.

**Conclusion**: Inside crossjoin, cluster all the sets from the same dimension together – this will result in great benefit to performance.

---

## Gross margin - dense vs. sparse block evaluation mode in MDX

_Published 2008-11-01 16:23 · Tags: performance, mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/11/01/gross-margin-dense-vs-sparse-block-evaluation-mode-in-mdx.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/11/01/gross-margin-dense-vs-sparse-block-evaluation-mode-in-mdx.aspx))_

[Gross margin](http://en.wikipedia.org/wiki/Gross_margin) (also known as [Gross profit margin](http://en.wikipedia.org/wiki/Gross_profit_margin) or Gross profit rate) is defined as (Revenue – Cost of Sales)/Revenue. In terms of Adventure Works sample database we can write this in MDX as

```
[Gross Margin] = ([Measures].[Internet Sales Amount] - [Measures].[Internet Total Product Cost]) / [Measures].[Internet Sales Amount];
```

While this expression is simple enough, it might be tempting to try to optimize it. If we look at the evaluation tree for this expression – we will see 5 nodes in it: Fetching values for Internet Sales Amount twice – because it appears twice in the expression, fetching values for Total Cost, one minus operation and one division operation. Accessing Internet Sales Amount twice is not really a problem, because second access is going to come from cache anyway, but one might think that removing this extra operation would still improve thing, if only a little.

So, perhaps we can rewrite the formula using simple math equivalence: (a-b)/a = 1 – b/a

The first problem with this rewrite is that it is not always correct. In math it relies on the fact that a/a=1, but is is only true when a \<> 0. The result of a/a is undefined when a=0. In MDX, 0/0 will also result in undefined number, usually formatted as “-1.#IND”. But more interesting question is what would happen in MDX when a is empty, i.e. has value of NULL. In MDX NULL/NULL = NULL, therefore when both Sales and Cost are empty, i.e. there is no record in the fact table, the two formulas are going to give different results.

```
(a-b)/a = NULL when a = NULL and b = NULL
1 – b/a = 1    when a = NULL and b = NULL
```

So at very least someone first need to set exact definition of Gross margin at the coordinates where no sales occurred. Is Gross margin 100% there or is it empty as well ?

But I want to direct your attention to the performance aspect of this change. Remember, it seemed that 1-b/a would perform a little bit better – is it really so ? Let’s compare both approaches side by side in AS2005 using [MDX Studio](http://www.mdxstudio.com).

```
// Gross margin using 1-a/b
WITH
  MEMBER [Gross Margin] AS
       1
    -
        [Measures].[Internet Total Product Cost]
      /
        [Measures].[Internet Sales Amount]
    , FORMAT_STRING = 'Percent'
  MEMBER [Max Gross Margin] AS
    Max
    (
      (
        [Customer].[Customer Geography].[Customer]
       ,[Product].[Product Categories].[Subcategory]
       ,[Date].[Calendar].[Calendar Year]
      )
     ,[Measures].[Gross Margin]
    )
SELECT
  [Measures].[Max Gross Margin] ON 0
FROM [Adventure Works];
```

```
Time              : 6 sec 640 ms
Calc covers       : 6
Cells calculated  : 1
Sonar subcubes    : 2
NON EMPTYs        : 0
Autoexists        : 1
EXISTINGs         : 0
SE queries        : 2
Cache hits        : 3
Cache misses      : 1
Cache inserts     : 1
Cache lookups     : 4
Memory Usage KB   : 88840
```

```
WITH
  MEMBER [Gross Margin] AS
      (
        [Measures].[Internet Sales Amount]
      -
        [Measures].[Internet Total Product Cost]
      )
    /
      [Measures].[Internet Sales Amount]
    , FORMAT_STRING = 'Percent'
  MEMBER [Max Gross Margin] AS
    Max
    (
      (
        [Customer].[Customer Geography].[Customer]
       ,[Product].[Product Categories].[Subcategory]
       ,[Date].[Calendar].[Calendar Year]
      )
     ,[Measures].[Gross Margin]
    )
SELECT
  [Measures].[Max Gross Margin] ON 0
FROM [Adventure Works];
```

```
Time              : 234 ms
Calc covers       : 7
Cells calculated  : 1
Sonar subcubes    : 1
NON EMPTYs        : 0
Autoexists        : 0
EXISTINGs         : 0
SE queries        : 3
Cache hits        : 3
Cache misses      : 1
Cache inserts     : 1
Cache lookups     : 4
Memory Usage KB   : 0
```

The results come shockingly different. Almost 7 seconds for the “optimized” approach, and mere 234 ms for the original approach. Let’s try to understand why. First let’s compare the number of SE queries. It is 3 in the (a-b)/a approach, and 2 in the 1-b/a – so our optimization to reduce number of SE queries to fetch Internet Sales Amount indeed worked (and as we can see from hierarchical profiling), on cold cache run, only first SE query went for partitions, the other two came from cache).

Usually, when we get such a big difference in the results, we suspect that slow query executes in the cell-by-cell mode, and fast query executes in the block mode. However, there is no reason to believe that the slow query went through cell-by-cell mode. Both expressions use exactly same operands: minus and divide, and both of these are optimized for block mode. Perfmon counters from the run also don’t give evidence for the cell-by-cell mode. But then, if both queries indeed went through block mode, why one query is so much significantly slower than the other one ?

The answer lies in the density and sparsity characteristics of the space. Let’s take closer look at both evaluation subtrees:

```
Operator "/"
 |
 +-- Operator "-"
 |    |
 |    +-- SE Data (Internet Sales Amount, Customer, Subcategory, Year)
 |    |
 |    +-- SE Data (Internet Total Product Cost, Customer, Subcategory, Year)
 |
 +-- SE Data (Internet Sales Amount, Customer, Subcategory, Year)
```

In this tree every leaf element is SE Data, and it is sparse – i.e. even though the query subcubes cover big space, the SE Data node only fetches records that exist in fact table, i.e. non empty data. Both “/” and “-” operators operate efficiently on sparse data, because they can iterate only over non-empty cells (the algorithm for operator “\*” was explained [here](#performance-of-multiplication-in-mdx), the algorithms for “/” and “-” are slightly more complicated, but similar).

Now the evaluation subtree for the slow query:

```
Operator "-"
 |
 +-- Constant (1) (Customer, Subcategory, Year)
 |
 +-- Operator "/"
      |
      +-- SE Data (Internet Total Product Cost, Customer, Subcategory, Year)
      |
      +-- SE Data (Internet Sales Amount, Customer, Subcategory, Year)
```

Here we have two leaf nodes of SE Data – no problem with them, but another leaf node is constant 1. Since it is constant, it will evaluate the same value over all the cells in its subcube – and this value, 1, is not NULL. Therefore, this node evaluates to non empty result in every single cell. So while the query plan is still using block mode, it doesn’t get much benefit out of it, because the “block” is dense, there is no single empty cell in it, and while algorithm says to iterate over non empty cells, it ends up iterating over every cell, which makes it as slow as if it was in cell by cell mode.

---

## Custom filters with MDX subcubes

_Published 2008-11-03 23:30 · Tags: mdx, client apps_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/11/03/custom-filters-with-mdx-subcubes.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/11/03/custom-filters-with-mdx-subcubes.aspx))_

[Omniture Discover](http://www.omniture.com/en/products/web_analytics/discover) is not general purpose OLAP client tool. Rather it is specialized application that lets users to explore data from the Omniture’s Web Analytics product. But it does look and feel like an OLAP browser – which is not surprising, since “A” in OLAP stands for “Analysis”, and the product is all about analyzing web site performance. Omniture model feels like typical cube too - there are dimensions (called segments), and there are measures (called metrics), and there are drilldowns, pivots, aggregations etc. However, there is something not typical about this client tool – the way it handles slicers. Usually, OLAP client provides a UI element called slicer or filter or page field or something similar, where user can choose how the current view should be sliced. UI for slicer does differ between applications, from classic drilldown list to calendar control for Time dimension to something else, but there is always something to choose the current slice. Omniture Discover doesn’t have this. Instead, it uses different paradigm. User is expected to define “custom segments”, which really are dimension filters, but they are given names and list of these segments is stored in special folder. Then user can apply these predefined filters to any report view. The definitions of the segments are very flexible, they really can be arbitrary expressions – something from “Last 3 days” (filter on Time) to “Users referred by [www.live.com](http://www.live.com) through paid search campaign who bought product in specific category” (filter on Referer, Action and Product dimensions) etc. Dimensions used in the custom segment definition can be included in the report, and can be omitted from it – the filter is applied in either case. The only limitation is that only one such segment can be applied to the report at a time – if the user want to combine two custom segments, he needs to create a new one. First I was taken aback by how unusual this approach was, but then I saw that it could come in handy sometimes.

So this is an interesting approach, how could we add this capability to existing Analysis Services client tools ? Well, the only way to extend existing client UI functionality is through actions, so it is clear we will need to use actions here, but how can we implement custom segments in MDX ? Actually, MDX has perfect solution for that – and it is [CREATE SUBCUBE](http://msdn.microsoft.com/en-us/library/ms144916.aspx) statement – in fact – this is exactly what CREATE SUBCUBE was invented for in the first place – to be able to apply arbitrary custom filters on any MDX query. CREATE SUBCUBE sets this filter in the session state, and all MDX queries executed after it are affected by it.

Let’s take few examples from Adventure Works 2008 cube to demonstrate this approach in action:

1\. Filtering on named set.

In this example, we want to limit analysis to the top 50 customers. Fortunately, Adventure Works cube already has named set defined inside MDX Script which defines these customers. So, our CREATE SUBCUBE will be fairly simple:

```
CREATE SUBCUBE [Adventure Works] AS (SELECT [Top 50 Customers] ON 0 FROM [Adventure Works])
```

The only tricky thing here to remember is how actions work in Analysis Services. The action expression is an MDX expression, which, in case of STATEMENT action type, should return string representing MDX statement to be executed by the client tool. Therefore, in the action expression field – we need to put a string with statement inside, not the statement itself. This will become more clear in example 3.

Here is how action definition will look like:

```
Name          : Top 50 Customers
Target type   : Cells
Target object : All cells
Type          : Statement
Expression    : "CREATE SUBCUBE [Adventure Works] AS (SELECT [Top 50 Customers] ON 0 FROM [Adventure Works])"
Invocation    : Interactive
Caption       : Top 50 Customers
Caption is MDX: false
```

This action now works fine inside cube browser – once executed, the current view needs to be refreshed (OWC doesn’t do it automatically after action execution) to reflect the currently set filter. The action will work in any client tool which properly supports statement actions. Unfortunately, it seems like Excel 2007 is not such a tool – I wasn’t able to get statement actions to work in it.

2\. Filtering on multiple dimensions.

Of course the custom filters don’t have to be on single attribute, hierarchy or dimension – they can employ any combination of those. In this example, we want to filter on transactions performed by customers with low income, but on high priced products, perhaps this segment is susceptible for fraud.

We have Yearly Income attribute in the Customer dimension, and we will pick “10000-30000” bucket as “low income” indicator. The Product dimension has List Price attribute, and we will take all the members with value above $1700 as high priced products – in MDX this is best done with range set operator [Product].[List Price].&[1700.99] : NULL

```
CREATE SUBCUBE [Adventure Works] AS
(
SELECT
   [Customer].[Yearly Income].&[0] * {[Product].[List Price].&[1700.99] : NULL}  ON 0
   FROM [Adventure Works]
)
```

The action definition would be

```
Name          : Potential Fraud
Target type   : Cells
Target object : All cells
Type          : Statement
Expression    : "CREATE SUBCUBE [Adventure Works] AS
  (SELECT [Customer].[Yearly Income].&[0] * {[Product].[List Price].&[1700.99] : NULL} ON 0
  FROM [Adventure Works])"
Invocation    : Interactive
Caption       : Potential Fraud
Caption is MDX: false
```

3\. Dynamic (context dependant) filters

So far we only explored static filters – i.e. they always defined the same subspace, regardless of the position in the cube. This is how all Omniture custom segments work. However, MDX is, of course more powerful than that ! Action expression is called expression for a reason – it doesn’t have to return the constant string all the time. Let’s say we want to build a filter which will return last 3 months starting with the current month. In MDX we can do this easily using range set operator over Lag. The action target this time will be members of the Month attribute – because it only makes sense to count 3 months back if we are at granularity of Month (or if we are below it – so we could also define similar action over Days as well). The client tool will send the current Month coordinate, and it can be used inside MDX by referring to CurrentMember in the Month hierarchy. With some simple string concatenations (which unfortunately are always required to make dynamic action) we will get the following for action expression:

```
"CREATE SUBCUBE [Adventure Works] AS (SELECT " +
[Date].[Month Name].CurrentMember.UniqueName +
".Lag(2):" + [Date].[Month Name].CurrentMember.UniqueName +
" ON 0 FROM [Adventure Works])"
```

The rest of parameters for the action are

```
Name          : Last 3 Months
Target type   : Attribute Members
Target object : Date.Month Name
Type          : Statement
Expression    : see above
Invocation    : Interactive
Caption       : Last 3 Months
Caption is MDX: false
```

4\. Arbitrary complex filters

So far every filter we have discussed – was theoretically possible to define using standard slicer UI in client tools. That’s because every condition we put was either on single hierarchy or when it was on multiple hierarchies, they were combined using AND logic, i.e. using CrossJoin operator. But custom filters can be arbitrary complex – they can include any condition logic, combination of AND, OR, NOT, XOR and other logical operators. The good news are that even though it is usually impossible to set such complex filters in standard UI, it is totally possible with custom CREATE SUBCUBE statement. Let’s take the following example: We want to define a segment of customers with family. Definition of family means that either customer is married, or he has children. Customer dimension has the Marital Status attribute – so this will give us married or not information, and Customer dimension also has Number of Children attribute – everything which is not 0 – counts as having children – in MDX this can be easily coded with set unary operator "-". Now we need to figure out how to implement OR logic condition with sets – the answer is to use Union operator. We will union married customers no matter how many children they have, and customers with children no matter what their marital status is. Of course, there will be big overlap between these two sets, but CREATE SUBCUBE is going to do the right thing – it guarantees that there will be no double counting even if the set used to define it has duplicates.

```
CREATE SUBCUBE [Adventure Works] AS
(SELECT
   {([Customer].[Marital Status].&[M], [Customer].[Total Children].[All Customers])
    ,([Customer].[Marital Status].[All Customers],-{[Customer].[Total Children].&[0]})}
ON 0 FROM [Adventure Works])
```

The resulting union set has interesting shape – it cannot be represented as pure crossjoin of attribute hierarchies. Such sets are nicknamed “arbitrary shaped sets” in Analysis Services, because they represent shapes of arbitrary complexity. Analysis Services in general doesn’t like arbitrary shaped sets, and there are often performance issues when using them, but if the business requirement calls for them – they can be used and will work correctly, although not most efficiently.

5\. Clearing up

And, of course, we also need to provide a way for the user to remove whatever filter he had set. This is done with [DROP SUBCUBE](http://technet.microsoft.com/en-us/library/ms145975.aspx) command, so we need to provision one more action to clear things up.

```
Name          : Clear Segments
Target type   : Cells
Target object : All cells
Type          : Statement
Expression    : "DROP SUBCUBE [Adventure Works]"
Invocation    : Interactive
Caption       : Clear Segments
Caption is MDX: false
```

---

## AS2008 MDX: subselects and CREATE SUBCUBE in non-visual mode

_Published 2008-11-04 00:22 · Tags: mdx_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/11/04/as2008-mdx-subselects-and-create-subcube-in-non-visual-mode.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/11/04/as2008-mdx-subselects-and-create-subcube-in-non-visual-mode.aspx))_

There were not very many changes to MDX syntax in AS2008, and Vidas Matelis described most of them in his blog [here](http://www.ssas-info.com/analysis-services-articles/58-ssas-2008/901-ssas-2008-katmai-mdx-changes) (for his list of all changes in AS2008 check [this blog entry](http://www.ssas-info.com/analysis-services-articles/58-ssas-2008/710-ssas-2008-katmai-change-summary)). I just noticed that there is at least one more change which Vidas didn’t include, but which is somewhat important: ability to define CREATE SUBCUBE and subselects in non visual mode.

To understand this, we need to understand what CREATE SUBCUBE does. It really does two things:

1\. Implicit Exists between the set in CREATE SUBCUBE and query axis, query named sets including top level set functions (for more details see blog "[Slicer and axis interaction in MDX Part 2 - Implicit Exists](#slicer-and-axis-interaction-in-mdx-part-2---implicit-exists)" – even though it talks about WHERE clause, everything from that entry equally applies to subselects and CREATE SUBCUBE as well)

2\. Applies visual totals to the values of physical measures even within expressions if there are no coordinate overwrites.

Let’s look into this deeper. Consider the following example:

```
CREATE SUBCUBE [Adventure Works] AS
 (SELECT
    {
       [Customer].[Customer Geography].[City].&[Redmond]&[WA]
      ,[Customer].[Customer Geography].[City].&[Seattle]&[WA]
    } ON 0
  FROM [Adventure Works])
```

We are creating filter to include only two cities – Redmond and Seattle. Now if we send the following query:

```
WITH
 MEMBER [Measures].[Gross Margin] AS [Measures].[Internet Gross Profit]/[Measures].[Internet Sales Amount]
   ,FORMAT_STRING = 'Percent'
SELECT {[Measures].[Internet Sales Amount], [Measures].[Internet Gross Profit],[Measures].[Gross Margin]} ON 0
, [Customer].[City].MEMBERS ON 1
FROM [Adventure Works]
```

|  | Internet Sales Amount | Internet Gross Profit | Gross Margin |
|---|---|---|---|
| All Customers | $153,989.23 | $64,075.99 | 41.61% |
| Redmond | $78,824.37 | $33,150.36 | 42.06% |
| Seattle | $75,164.86 | $30,925.63 | 41.14% |

We will observe two things. First, we only get two cities on row axis – that’s the implicit exists part. Second, the values for physical measure Internet Sales Amount, cube defined calculated measure Internet Gross Profit and query defined calculated measure Gross Margin – are all visual totals, i.e. they all are computed using data for only two cities defined by the CREATE SUBCUBE command.

AS2008 adds capability to only keep implicit exists behavior, and to return real totals as opposed to visual totals. The syntax is described in [MSDN documentation](http://msdn.microsoft.com/en-us/library/ms144916.aspx) and in our example it will be (note that **NON VISUAL** keywords)

```
CREATE SUBCUBE [Adventure Works] AS NON VISUAL
 (SELECT
    {
       [Customer].[Customer Geography].[City].&[Redmond]&[WA]
      ,[Customer].[Customer Geography].[City].&[Seattle]&[WA]
    } ON 0
  FROM [Adventure Works])
```

Now if we execute the same query, the result is different:

|  | Internet Sales Amount | Internet Gross Profit | Gross Margin |
|---|---|---|---|
| All Customers | $29,358,677.22 | $12,080,883.65 | 41.15% |
| Redmond | $78,824.37 | $33,150.36 | 42.06% |
| Seattle | $75,164.86 | $30,925.63 | 41.14% |

The implicit exists still happens, we see only two cities, but there is no visual totals anymore. Both physical and calculated measures are computed now as if there were no CREATE SUBCUBE. Same functionality applies also to subselects (documented on MSDN [here](http://msdn.microsoft.com/en-us/library/ms146002.aspx)).

Why is this important ? Remember, that Excel 2007 uses subselects to implement multiselect functionality. However, since subselects only supported visual totals mode before AS2008, Excel team was forced to remove ability to show non-visual totals in PivotTables. This caused users dissatisfaction, since users wanted to have control over numbers in PivotTables, just like with previous versions of Excel and Analysis Services. This problem is well documented, for example in "[Common Questions Around Excel 2007 OLAP PivotTables](http://blogs.msdn.com/excel/archive/2008/02/05/common-questions-around-excel-2007-OLAP-PivotTables.aspx)" blog entry by Allan Folting from Excel team. So implementing NON VISUAL mode in AS2008 is a key enabling feature to Excel to be able to restore this PivotTables functionality in the future releases.

---

## Deep dive to MDX presentation - slides

_Published 2008-12-31 12:54_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2008/12/31/deep-dive-to-mdx-presentation-slides.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2008/12/31/deep-dive-to-mdx-presentation-slides.aspx))_

During [SQL PASS 2008 summit](http://summit2008.sqlpass.org/), I gave full day preconference seminar “[Deep Dive to MDX](http://summit2008.sqlpass.org/precon-mosha-pasumansky.html)”. The evaluation forms now have arrived, and the scores for the content, relevance and depth portion of the seminar are very good. The scores are not as high, however, for the time allocated (people argued that it should’ve been 2 days instead of one), and for the materials (since nobody received any materials). Both points are valid, one day turned out to be not enough, and perhaps two days wouldn’t have been enough either, since I got into less than a half of material that I had prepared. Also, due to some issues, I couldn’t hand down the presentation material – slides and MDX queries/calculations. These issues are cleared now, and I will start uploading the slides from the presentation. I don’t suppose they will be very useful for people who didn’t attend the session, since slides really only contain major talking points, and the rest was delivered verbally, but they probably will be very useful for people who did attend.

The time allowed to cover the following subjects:

- Overall Architecture
- Subcubes
- Sonar
- Storage Engine query plan
- Storage Engine cache
- Formula Engine query plan
  - Block mode
- Formula Engine cache
- Sets

More detailed Table of Content can be found [here](http://cid-74f04d1ea28ece4e.skydrive.live.com/self.aspx/Deep%20Dive%20to%20MDX/Table%20of%20Content.docx).

I will do series of posts uploading one subject at a time. The first subject is “Overall Architecture”, and it gives high-level picture of the components discussed further in the presentation. The slides are [here](http://cid-74f04d1ea28ece4e.skydrive.live.com/self.aspx/Deep%20Dive%20to%20MDX/Introduction.pptx).

Slightly unrelated announcement: [MDX Studio](http://www.mdxstudio.com/) 0.4.11 was also released today, with multiple UI enhancements, docked windows (Visual Studio style) etc. Versions for SSAS 2005 and SSAS 2008 are available, and can be downloaded from [here](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.11).

---

## WolframAlpha

_Published 2009-05-14 23:52_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2009/05/14/wolframalpha.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2009/05/14/wolframalpha.aspx))_

Integration of BI and Search became a popular subject couple of years ago. No doubt, it was heavily influenced by the “Google revolution”. Search is a hugely successful application. It features simple and natural UI - free form text, yet it is extremely powerful and gives access to pretty much all of the world freely available information (i.e. on Internet). Sounds very close to the mission of the BI. So several of BI vendors tried to jump on the Search bandwagon, and integrate search-like functionality into the products. None were very successful with it – it didn’t catch up.

Having worked on BI for quite a while, and recently having worked on Search, I grew more and more skeptical that meaningful integration of BI and Search was possible. It just seemed too difficult to do anything non trivial. (and it didn’t help to remember English Query fiasco, even though its last version could talk to the SSAS cubes).

But then I saw today [WolframAlpha](http://www.wolframalpha.com), and I was completely awed by it. If it could do even half of the things that you see in the promotional video – it is pretty amazing. And with [Stephen Wolfram](http://en.wikipedia.org/wiki/Stephen_Wolfram) genius behind it – I have no doubt it really can do all of that. It launches tomorrow, so we will have a chance to try it out for real, and in the meantime – watch this screencast video of what it promises to do: [http://www.wolframalpha.com/screencast/introducingwolframalpha.html](http://www.wolframalpha.com/screencast/introducingwolframalpha.html).

---

## Good Bye BI

_Published 2009-12-29 5:23_  
_Original: <http://sqlblog.com/blogs/mosha/archive/2009/12/29/good-bye-bi.aspx> ([archived](https://web.archive.org/web/2010/http://sqlblog.com/blogs/mosha/archive/2009/12/29/good-bye-bi.aspx))_

_"Every new beginning comes from some other beginning's end" (_[_Seneca_](http://en.wikipedia.org/wiki/Seneca_the_Younger)_)_

I spent big chunk of my professional career working on what we call today BI. From Panorama, coding some of the innovative cutting-edge (back then) algorithms, to Microsoft with mission "Bring BI to the masses", inventing MDX and developing what became the best and most widely used OLAP server in the industry, to working on the huge scale distributed BI systems for Microsoft online division.

And then a year ago, I decided to do something else. So from last February, I joined the team working on search engine, which shipped this summer - [bing](http://www.bing.com/). It is a fascinating field, with so many interesting things to do, so I quickly became entirely consumed by it. This left pretty much no time to even follow after what is happening in the BI industry, let alone participate in it. So I bid farewell to BI world, and wish all the best to all of you.

Some of the legacies which still are relevant:

\- This blog: [http://sqlblog.com/blogs/mosha/](http://sqlblog.com/blogs/mosha/). Most of the questions I get (which I still get daily) can be answered by one of the posts I made in the past 5 years.

\- MDX Studio: [http://www.ssas-info.com/forum/3-mdx-studio](http://www.ssas-info.com/forum/3-mdx-studio). Last release currently is 0.4.14, and can be downloaded from [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.14?sa=694070447](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/MDXStudio/v0.4.14?sa=694070447)

\- Materials from the "Deep dive to MDX" presentation at SQL PASS 2008: [http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/Deep%20Dive%20to%20MDX](http://cid-74f04d1ea28ece4e.skydrive.live.com/browse.aspx/Deep%20Dive%20to%20MDX).

Thanks and good bye.

Mosha.
