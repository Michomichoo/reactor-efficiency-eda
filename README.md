# Analysis of Reactors in a plant based on Efficiency

## Objectives:
### Using tools in Python and others,to analyze how reactors behave after a process, especially in terms of efficiency, considering material quantity, lot size, and other variables.

## Questions to Answer:

- Which is the mean efficiency of each reactor in every run? 
- Is each reactor performing well based on the calculated results?
- What is the mean efficiency of each reactor per run?
- Which reactor had the best efficiency? 
- How variable is each reactor across all runs? 
- Are there significant differences between reactors? 
- Which reactor is the best to operate and why?
- How probable is every efficiency in all the reactors measured? 
- What is the behavior of efficiency related to pressure?
- What is the behavior of efficiency related to temperature?
- What is the global behavior in plant with all reactors?





## Quartile Distribution
![Boxplot](images/boxplot.png)
## Mean efficiency in each reactor
![Mean_efficiency](images/mean_efficiency.png)
## Acordding to the charts, the following questions were answered:
### Is each reactor performing well based on the calculated results?
- No, according to the Quartile Distribution Graphic: 
    - The best reactor was number 1, even though half of its data(IQR) is in a range of 0.5-0.6, 
    - The worst reactor was the number 3, with a less variation in its range but with the half data in a range of 0.4-0.45
    - Reactors  has a variability that goes from 0.5-0.7 but the full data can be found from 0.4-0.88, making this reactor so variable
    - Reactor 4 goes from 0.45-0.6, being the third best reactor in plant
    - Reactor 5 has the second best performance with a variability from 0.45 to 0.7, having a high efficiency in many runs, but even so, it presents a high variability

### Which reactor had the best efficiency?
- According to the quartile graphic the reactor number 2,1 and 3 got a high efficiency but 2 did it more times than the others

### How variable is each reactor across all runs? 
- Reactor 1 has a considerable variability which goes from 0.5-0.6(IQR) mainly
- Reactor 2 has a high variability 0.5-07(IQR)
- Reactor 3 has the lowest variability because its IQR goes from 0.4 to 0.45
- Reactor 4 has a variability from 0.45-0.6
- Reactor 5 has the biggest variability because it goes from 0.45 to 0.7

### Are there significant differences between reactors?
- Leaving aside Reactor 3, the rest of them had a similar variability

### Which reactor is the best to operate and why?
- The best one is Reactor 2, despite high variability, it only comes in weird times, its operation has a IQR which goes from 0.5-0.7 and a Mean of 0.6, that means this Reactor will have efficiencies above 0.5

### How probable is every efficiency in all the reactors measured? 
## Pmf (Probability mass function)
![Pmf](images/pmf_graphic.png)
- The most probable effiencies are "0.45" and "0.5", the process in reactors has a low probability of having values above "0.6"

### What is the mean efficiency of each reactor per run?
- Reactor 1 : 0.62
- Reactor 2 : 0.62
- Reactor 3 : 0.44
- Reactor 4 : 0.58
- Reactor 5 :  0.56

### What is the behavior of efficiency related to pressure?

![Pressure](images/pressure_vs_efficiency.png)
- The higher the pressure the higher the efficiency in all the plant

### What is the behavior of efficiency related to temperature?
![Temperature](images/temperature_vs_efficiency.png)
- In general, the higher the temperature, the higher the efficiency, although a few data points deviate from this trend.

### What is the global behavior in plant with all reactors?
![Main_Boxplot](images/Boxxplot.png)
- Accordind to the graphic,Reactors together had efficiencies from 0.4-0.7 with some anormal above 0.87, the most of data is contained in a range of 0.45-0.6

# Summary 
### All reactors in plant exhibited ineficient performance, some of them having a high variability resulting in highly variable product quality, therefore this situation it is recommended to optimize the plant
