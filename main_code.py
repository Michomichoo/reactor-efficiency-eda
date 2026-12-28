# OBJECTIVE:
# Using tools in Python and others,to analyze how reactors behave after a process,
# especially in terms of efficiency, considering material quantity, lot size,
# and other variables.

# Questions to answer:

# Which is the mean efficiency of each reactor in every run?
# Is each reactor performing well based on the calculated results?
# What is the mean efficiency of each reactor per run, and what is the overall mean (mean of means)?
# Which reactor had the best efficiency?
# How variable is each reactor across all runs?
# Are there reactors with good efficiency but high variability?
# Are there significant differences between reactors?
# Which reactor is the best to operate and why?
#How probable is every efficiency in all the reactors measured
# Is the process improving or worsening over time?

#importing the librarys needed
import pandas as pd
import numpy as np
import empiricaldist
import matplotlib.pyplot as plt
import seaborn as sns

#Creating a function where my csv will be 
def df_creation():
    #creating a random generator numbers
    rng=np.random.default_rng(1)
    reactors_list=[]
    for i in range(1,5+1):
        reactor=f"Reactor_{i}"
        for e in range(1,5+1):
            run=f"run{e}"
            pressure=rng.integers(1,4)
            temperature=rng.integers(70,91)
            inflow=100
            if  70<=temperature<=75:
                if pressure== 1:
                    efficiency=0.4
                elif pressure==2:
                    efficiency=0.45
                elif pressure==3:
                    efficiency=0.5
            elif  75<=temperature<=80:
                if pressure== 1:
                    efficiency=0.45
                elif pressure==2:
                    efficiency=0.5
                elif pressure==3:
                    efficiency=0.6
            elif  80<=temperature<=90: 
                if pressure== 1:
                    efficiency=0.6
                elif pressure==2:
                    efficiency=0.7
                elif pressure==3:
                    efficiency=0.88 
            else:
                raise ValueError("Temperature out of range") #in the case temperature fails
            outflow=inflow*efficiency
            dictionary={
                "reactor":reactor,
                "run":run,
                "efficiency":efficiency,
                "temperature [ºF]":temperature,
                "pressure [bar]":pressure,
                "inflow [kmol/h]":inflow,
                "outflow[kmol/h]":outflow
            }
            reactors_list.append(dictionary)
    df=pd.DataFrame(reactors_list)
    return df
            
                            
dff=df_creation()

#Reading the previously created csv
df_created=pd.read_csv("Proyecto_1\\Reactors.csv")
print(df_created)
df=df_created
#df.dtypes.value_counts() in case i want to count the number of values in my df
#df.isnull().any() in case i want to see if theres a value in general with "nule"

#statistics about numerical data
l=df.describe()
print(l)

#information about ojects data
n=df.describe(include="object")
print(n)

df[["reactor","run"]]=df[["reactor","run"]].astype("category")

df.dtypes


#watching de behavor of the presure in each reactor 
# df["pressure [bar]"].value_counts().plot(y="number",kind="bar")
# plt.xlabel("Presure [bar]")
# plt.ylabel("Number of reactors")
# plt.show()

#Question 1, What is the mean efficiency of each reactor?
print(df.groupby("reactor").efficiency.mean().reset_index().transpose().to_string(header=False))

def global_statistics():
    statistics={
    #Global Efficiency of all reactors and other statistics :
    "standard_desviation_effi":df.efficiency.std(ddof=0),
    "mean_effi":df.efficiency.mean(),
    "max_value":df["efficiency"].max(),
    "min_value":df.efficiency.min(),
    "range":df["efficiency"].max()-df.efficiency.min(),
    "median":df.efficiency.median(),
    "quantile1":df.efficiency.quantile(0.25),
    "quantile2":df.efficiency.quantile(0.5),
    "quantile3":df.efficiency.quantile(0.75),
    "interquantile_range":df.efficiency.quantile(0.75)-df.efficiency.quantile(0.25)
    }
    print("\n")
    print("=========================")
    print("Global_statistics_all_reactors_in_plant")
    for label,value in statistics.items():
        print(f"{label.capitalize()}:{value:.2f}")
    print("=========================")
    print("\n")
    standard_desviation_effi,mean_effi,max_value,min_value,range,median,quantile_1,quantile_2,quantile_3,interquantile_range=statistics.values()

#Question 2, the performing of each reactor:
def reactor(df_used,reactors_name):
    efficiency_used=df_used[df_used["reactor"]==reactors_name]["efficiency"]
    print("=========================")
    print(reactors_name.replace("_"," "))
    print(f"Standard desviation: {efficiency_used.std(ddof=0):.2f}")
    print(f"Mean: {efficiency_used.mean():.2f}")
    print(f"Median: {efficiency_used.median():.2f}")
    print(f"Q1: {efficiency_used.quantile(0.25):.2f}")
    print(f"Q2: {efficiency_used.quantile(0.5):.2f}")
    print(f"Q3: {efficiency_used.quantile(0.75):.2f}")
    print(f"IQR: {(efficiency_used.quantile(0.75) - efficiency_used.quantile(0.25)):.2f}")
    print("=========================")
    print("\n")
    print("\n")
    


def reactors_efficiency_main_function(df_plant):
    print("\n")
    print(f"---Starting the plant process---")
    global_statistics()
    for i in range(1,6):
        reactor(df_plant,f"Reactor_{i}")
    print(f"End of report")
    
    

reactors_efficiency_main_function(df)


def creating_graphics(information,x_axis,y_axis,kindd,graphic_name):
    g=sns.catplot(
       data=information,
       x=x_axis,
       y=y_axis,
       kind=kindd 
    )
    g.set(
        title=graphic_name,
    )
    plt.savefig(f"Proyecto_1/images/{graphic_name.lower().replace(' ','_')}.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()

def running_graphics():
    iterable_list_axis_x=["reactor","pressure [bar]","temperature [ºF]","reactor"]
    iterable_list_axis_y=["efficiency","efficiency","efficiency","efficiency"]
    iterable_kind=["bar","bar","bar","box"]
    graphic_name=["Mean Efficiency","Pressure vs Efficiency","Temperature vs Efficiency","Boxplot"]
    for x,y,kind,g in zip(iterable_list_axis_x,iterable_list_axis_y,iterable_kind,graphic_name):
        creating_graphics(df,x,y,kind,g)
    #behavior with quantiles in the plant(global all reactor´s efficiency)
    Boxplot=sns.boxplot(
        data=df,
        x="efficiency"  
    )
    Boxplot.set(
        title="Boxplot"
    )
    plt.savefig("Proyecto_1/images/Boxxplot.png", dpi=300, bbox_inches="tight")
    plt.show()
    plt.close()

pmf_graphic=empiricaldist.Pmf.from_seq(
        df["efficiency"],
        normalize=True
    )
pmf_graphic.bar(width=0.03)
plt.ylabel("Probability")
plt.xlabel("Efficiency")
plt.title("Probability of Efficiency")
plt.savefig("Proyecto_1/images/pmf_graphic.png", dpi=300, bbox_inches="tight")
plt.show()
plt.close()

running_graphics()








    




    
    



