# PySpark SQL

df.createOrReplaceTempView('employees')
df.createOrReplaceGlobalTempView('global_table')

result = spark.sql('''
    SELECT departemnt, count(*) as employee_count, avg(salary) as avg_salary, max(salary) as max_salary from employees where age>25 group by department having count(*)>5 order by avg_salary desc
''')
global_result = spark.sql(''' select * from global_temp.global_table ''')

result.show()

spark.sql(
    '''
    slect name, department, salary, rank() over(partition by department order by salary desc) as dept_rank, salary - lag(salary) over (partition by dept order by hire_date desc) as salary_diff from employee
'''
)

spark.sql(''' with dept_stats as(select department, avg(salary), stddev(salary) from employees group by department) slect e.name, e.salary, d.avg_sal, (e.salary-d.avg_sal)/d.std_dev from employee as e join dept_stats as d on e.depatemtn=d.department where abs((e.salary-d.avg_sal)/d.std_dev)>2''')