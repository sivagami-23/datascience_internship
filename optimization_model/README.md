# Business Optimization Using Linear Programming

## Project Overview
This project demonstrates how to solve a business problem using Linear Programming (LP) techniques in Python with the PuLP library.  
The goal is to maximize profit while considering real-world resource constraints.

---

## Problem Statement
A factory produces two products:

- **Product A**: Profit ₹40 per unit  
- **Product B**: Profit ₹30 per unit  

### Resource Constraints
- Machine hours available: 40  
- Labor hours available: 30  

| Product | Machine Hours | Labor Hours |
|--------|---------------|-------------|
| A      | 2             | 1           |
| B      | 1             | 1           |

### Objective
Maximize total profit given the above constraints.

---

## Solution Approach
1. **Decision Variables**:  
   - x → Units of Product A  
   - y → Units of Product B  

2. **Objective Function**:  
   Maximize Profit = 40*x + 30*y  

3. **Constraints**:  
   - 2*x + 1*y ≤ 40 (Machine hours)  
   - 1*x + 1*y ≤ 30 (Labor hours)  

4. **Implementation**:  
   - Used Python and PuLP library  
   - Defined LP problem, variables, objective function, and constraints  
   - Solved using PuLP solver  

---

## Results

| Product | Optimal Units |
|---------|---------------|
| A       | 10            |
| B       | 20            |

- **Maximum Profit**: ₹1000  

---

## Business Insights
- Product B should have more production due to lower machine hours requirement  
- Both machine and labor resources are fully utilized  
- Linear Programming helps optimize production and maximize profit  

---

## Conclusion
This project demonstrates practical application of optimization techniques for business decision-making.  
Using Python and PuLP simplifies modeling, solving, and analyzing Linear Programming problems efficiently.

---

## Instructions to Run
1. Open `business_optimization.ipynb` in Jupyter Notebook  
2. Ensure Python 3.10 (or above) and PuLP library installed  
   ```python
   %pip install pulp
