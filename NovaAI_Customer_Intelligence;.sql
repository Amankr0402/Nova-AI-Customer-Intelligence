create database NovaAI_Customer_Intelligence;
use  NovaAI_Customer_Intelligence;
SHOW TABLES;
SELECT * FROM customers_cleaned LIMIT 5;
DESCRIBE customers_cleaned;
select * from ai_usage_cleaned;
ALTER TABLE customers_cleaned
MODIFY CustomerID VARCHAR(20);
ALTER TABLE customers_cleaned
ADD PRIMARY KEY (CustomerID);

ALTER TABLE organizations_cleaned
MODIFY OrganizationID VARCHAR(20);

ALTER TABLE subscriptions_cleaned
MODIFY SubscriptionID VARCHAR(20);

ALTER TABLE sessions_cleaned
MODIFY SessionID VARCHAR(20);

ALTER TABLE ai_usage_cleaned
MODIFY UsageID VARCHAR(20);

ALTER TABLE support_tickets_cleaned
MODIFY TicketID VARCHAR(20);

ALTER TABLE organizations_cleaned
ADD PRIMARY KEY (OrganizationID);
ALTER TABLE subscriptions_cleaned
ADD PRIMARY KEY (SubscriptionID);
ALTER TABLE sessions_cleaned
ADD PRIMARY KEY (SessionID);
ALTER TABLE ai_usage_cleaned
ADD PRIMARY KEY (UsageID);
ALTER TABLE support_tickets_cleaned
ADD PRIMARY KEY (TicketID);

SELECT CustomerID, COUNT(*)
FROM customers_cleaned
GROUP BY CustomerID
HAVING COUNT(*) > 1;

describe subscriptions_cleaned;
ALTER TABLE subscriptions_cleaned
ADD CONSTRAINT fk_subscription_customer 
FOREIGN KEY (CustomerID)
REFERENCES customers_cleaned(CustomerID);

SHOW KEYS FROM customers_cleaned;
SHOW TABLE STATUS LIKE 'customers_cleaned';
SHOW TABLE STATUS LIKE 'subscriptions_cleaned';
SHOW CREATE TABLE subscriptions_cleaned;
SHOW KEYS FROM customers_cleaned;


SELECT COUNT(*) AS Total_Customers
FROM customers_cleaned;

-- 1Find all customers.
select * from Customers_cleaned;
-- 2Show only CustomerID, Country, and Age.
select CustomerID,Country,Age from Customers_cleaned;
-- 3Find all unique countries.
select distinct Country  from Customers_cleaned;
-- 4Find customers from India.
select * from Customers_cleaned
where Country="India";
-- 5Find customers older than 30 years.
select * from Customers_cleaned
where age>=30;
-- 6Find customers who are on the Pro plan.
select * from Customers_cleaned 
where currentPlan="pro";
-- 7Find customers from India who are on the Pro plan.
select * from Customers_cleaned
where country="India" and currentPlan="pro";
-- Q8. Find the total number of customers.
select count(*) from  Customers_cleaned;
-- Q9. Find the average age of customers.
select avg(age) from  Customers_cleaned;
-- Q10. Find the oldest customer age.
select min(age) from  Customers_cleaned;
-- Q11. Find the youngest customer age.
select max(age)  from  Customers_cleaned;
-- Q12. Find the total AI tokens used.
select sum(TokensUsed) from ai_usage_cleaned;

-- 13Count customers by country.
select count(*), Country from Customers_cleaned 
group by Country;
-- 14Count customers by subscription plan.
select plan,count(*) from subscriptions_cleaned
group by plan;
-- 15Count organizations by industry.
select * from organizations_cleaned;
select count(OrganizationID),industry from organizations_cleaned
group by industry;
-- 16Count support tickets by issue type
select * from support_tickets_cleaned;
select count(ticketID) , issueType from support_tickets_cleaned
group by issueType;
-- 17Count AI usage records by feature.
select  * from ai_usage_cleaned;
select count(UsageID), feature from ai_usage_cleaned group by feature;

-- 18Find countries with more than 1,000 customers.
select count(CustomerID) as total  ,country from customers_cleaned group by country  having total>=1000;
-- 19Find industries having more than 200 organizations.
select count(*) as total  ,industry from organizations_cleaned group by industry having total >200;
-- 20Find subscription plans with a large number of customers.
select distinct plan from subscriptions_cleaned;
select plan,count(CustomerID) from subscriptions_cleaned  group by plan  order by  count(CustomerID) desc ;

-- 21Show customer details along with their subscription details.
select c.CustomerID,c.FirstName,c.Email,s.plan,s.StartDate,s.RenewalDate from customers_cleaned as c
join subscriptions_cleaned as s
on c.CustomerID=s.CustomerID;

-- 22Show customer details along with session details.
select c.customerID,c.FirstName,c.Email,s.sessionID,s.logindate,s.sessiondurationminutes
from customers_cleaned as c
join sessions_cleaned as s
on c.customerID=s.customerID;

-- 23Show customer details along with AI usage details.
select c.customerID,c.FirstName,c.Email,a.feature,a.tokensused,a.responsetimeseconds from customers_cleaned as c
join ai_usage_cleaned as a
on c.customerid= a.customerid;
-- 24Show customer details along with support ticket details.
select c.customerid,c.industry,c.churnrisk,c.status ,s.ticketid,s.issuetype,s.priority from customers_cleaned as c
join support_tickets_cleaned as  s
on c.customerid= s.customerid;
-- 25Find the number of subscriptions by country.
select count(s.subscriptionID),c.country from customers_cleaned as c
join subscriptions_cleaned as s
on c.customerid= s.customerid
group by country;



/* =====================================================
   NOVAAI CUSTOMER INTELLIGENCE PROJECT
   BUSINESS ANALYSIS USING SQL
   ===================================================== */
   
   /* 1. Which countries contribute the highest number of customers? */
   select  count(customerid)as total_customers, country
    from  customers_cleaned
    group by country
    order by  total_customers desc 
    limit 1;
    
    /* 2. Which industries have the highest customer base? */
   select count(customerid)as totaal_customers, industry 
   from customers_cleaned
   group by industry
   order by  totaal_customers  desc
   limit 1;
   
   /* 3. Which countries have the highest average customer health score? */
   select avg(CustomerHealthScore)as avg_health ,country
   from customers_cleaned
   group by country
   order by avg_health desc
   limit 1;
   
   
   /* 4. Which subscription plan generates the highest revenue? */
   select * from subscriptions_cleaned;
   select sum(price) as total_revenue , plan
   from subscriptions_cleaned
   group by plan
   order by total_revenue desc
   limit 1;
   
   /* 5. Which countries generate the most revenue? */
   select c.country, sum(price) as total_revenue
   from customers_cleaned as c
   join subscriptions_cleaned as s
   on s.customerid= c.customerid
   group by country
   order by total_revenue desc
   limit 1;
   
   /* 6. Which industries generate the highest revenue? */
   select  c.industry,sum(price) as highest_revenue
   from customers_cleaned as c
   join subscriptions_cleaned as s
   on c.customerid= s.customerid
   group by industry
   order by  highest_revenue desc
   limit 1;
   
   /* 7. Which customers are the most active based on session count? */
   select * from sessions_cleaned;
   select customerid,count(*) as number_of_session
   from Sessions_cleaned
   group by customerid
   order by number_of_session desc
   limit 5;
   
   /* 8. Which device is used most frequently? */
   select * from sessions_cleaned;
   select count(*)as total_session,device 
   from sessions_cleaned
   group by device
   order by total_session desc
   limit 1;
   
   /* 9. Which device has the highest average session duration? */
   select avg(SessionDurationMinutes)as avg_session_duration,device 
   from sessions_cleaned
   group by device
   order by avg_session_duration desc
   limit 1;
   
   /* 10. Which AI feature is used most frequently? */
   select count(*) as no_of_usage ,feature
   from ai_usage_cleaned
   group by feature
   order by no_of_usage desc
   limit 1;
   
   /* 11. Which AI feature consumes the most tokens? */
   select  *  from ai_usage_cleaned ;
   select feature,
           sum(TokensUsed) as total_token
           from ai_usage_cleaned
           group by feature
           order by total_token desc
           limit 1
           ;
/* 12. Which subscription plans consume the most AI tokens? */
           select sum(tokensused)as total_tokens,s.plan 
           from ai_usage_cleaned as a
           join subscriptions_cleaned as s
           on a.customerid= s.customerid
           group by plan 
           order by total_tokens desc
           limit  1;
/* 13. What are the most common customer issues? */
select * from support_tickets_cleaned;
select count(*) as total_customer,issuetype
from support_tickets_cleaned
group by issuetype
order by total_customer desc
limit 1;
/* 14. Which countries generate the most support tickets? */
select c.country,count(TicketID) as number_of_id
from customers_cleaned as c
join support_tickets_cleaned as s
on s.customerid= c.customerid
group by country
order by number_of_id desc
limit 4; 

/* 15. Which subscription plans generate the most support tickets? */
select s.plan ,count(ticketid) as number_of_id
from subscriptions_cleaned as s
join support_tickets_cleaned as ss
on s.customerid= ss.customerid
group by plan
order by number_of_id desc
limit 1;
/* 16. Who are the Top 10 most valuable customers? */
select c.customerid,sum(su.price) as total_revenue,c.country,count(s.sessionid),sum(a.tokensused) as total_token
from customers_cleaned as c
join sessions_cleaned as s
    on c.customerid=s.customerid
join ai_usage_cleaned as a
    on c.customerid=a.customerid
join subscriptions_cleaned as su 
    on c.customerid = su.customerid
    group by c.customerid,c.country
    order by  total_revenue desc
    limit 10;
select * from subscriptions_cleaned;

/* 17. Which customer segments generate high revenue but low engagement? */
select c.industry,sum(su.price)as total_revenue,count(distinct s.Sessionid)as avg_session
from customers_cleaned as c
join subscriptions_cleaned as  su
on c.customerid=su.customerid
join sessions_cleaned as s
on c.customerid=s.customerid
group by industry
order by total_revenue desc
limit 5;

/* 18. Which customer segments should NovaAI prioritize for growth? */
SELECT c.Industry,
       COUNT(DISTINCT c.CustomerID) AS Total_Customers,
       SUM(su.Price) AS Total_Revenue,
       AVG(c.CustomerHealthScore) AS Avg_Health_Score
FROM customers_cleaned c
JOIN subscriptions_cleaned su
    ON c.CustomerID = su.CustomerID
GROUP BY c.Industry
ORDER BY Total_Revenue DESC, Avg_Health_Score DESC;