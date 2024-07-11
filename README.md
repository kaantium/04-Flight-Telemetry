# Flight Telemetry Data Analysis Project (BYG2)

## Project Description

This project is designed to analyze flight telemetry data from an aircraft and create various graphs. The application allows users to select specific parameters and visualize their time-dependent changes. Additionally, it performs calculations to obtain certain aerodynamic coefficients and coordinates.



## Requirements

- Python 3.7 or higher
- Required Python libraries:
  - numpy
  - pandas
  - matplotlib
  - tkinter

## Installation

To install the required Python libraries, use the following commands:

```bash
pip install numpy pandas matplotlib tk
```

## Usage

1. Run the `main.py` file to start the application.
2. Click on the `Log Dosyasını İçeri Aktar` button to upload the CSV file you want to analyze.
3. Select the parameters from the `Parameter Selection` panel. You can select multiple parameters.
4. Examine the time-dependent changes of the selected parameters on the graphs.
5. Click on a graph to open a detailed graph window.

## Libraries and Usage

### Numpy

Numpy is a library for scientific computing. In this project, it is used for mathematical operations and working with arrays.

### Pandas

Pandas is a library for data analysis and manipulation. In this project, it is used for reading and processing CSV files.

### Matplotlib

Matplotlib is a library for data visualization. In this project, it is used for drawing graphs.

### Tkinter

Tkinter is the standard GUI library for Python. In this project, it is used to create the user interface.

## Proof of Parameter Calculations

### Air Density

```math
ρ=ρ_0*(1-(L*h/T_0))^((g*M/(R*L))-1)
```
### Aerodynamic Coefficients (CL, CD, Cm)

#### Lift Coefficient (CL)

The lift coefficient (CL) is calculated using the following formula:

```python
data['CL'] = data['mass_kg'] * (data['az_m_s2'] + 9.81) / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
```

This formula is consistent with the fundamental lift force equation:

```math
CL = L/(0,5*ρ*V^2*S)
```

Reference: Anderson, J. D. (1999). *Aircraft Performance and Design*. McGraw-Hill Education.

### Drag Coefficient (CD)

The drag coefficient (CD) is calculated using the following formula:

```python
data['CD'] = data['mass_kg'] * 9.81 / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
```

This formula is consistent with the fundamental drag force equation:

```math
CD = D / (0,5*ρ*V^2*S)
```
Reference: Anderson, J. D. (1999). *Aircraft Performance and Design*. McGraw-Hill Education.

### Moment Coefficient (Cm)

The moment coefficient (Cm) is calculated using the following formula:

```python
data['Cm'] = data['alpha_rad'] * (data['mass_kg'] * 9.81 * CMAC) / (0.5 * data['rho'] * data['tas_m_s']**2 * S)
```

This formula is consistent with the fundamental moment equation:

```math
Cm = M / (0,5*ρ*V^2*S*c)
```

Reference: Anderson, J. D. (1999). *Aircraft Performance and Design*. McGraw-Hill Education.

### Conversion to Euler Angles (Roll, Pitch, Yaw)

Conversion from quaternions to Euler angles is performed using the following formulas:

**Roll (Φ):**

```math
ϕ = arctan2(2(q0*q1+q2*q3) , 1-2(q_1^2+q_2^2))
```

**Pitch (θ):**

```math
θ = arcsin(2(q0*q2+q3*q1))
```

**Yaw (Ψ):**

```math
ψ = arctan2(2(q0*q3+q1*q2) , 1-2(q_2^2+q_3^2))
```

Reference: Kuipers, J. B. (1999). *Quaternions and Rotation Sequences: A Primer with Applications to Orbits, Aerospace, and Virtual Reality*. Princeton University Press.

### NED Coordinates Calculation

NED coordinates are calculated using the following formulas:

**North Coordinate:**

```math
north = (latitude - latitude_(ref))*111320
```

**East Coordinate:**

```math
east = (longitude-longitude_(ref))*(40075000*cos(latitude_(ref))/360)
```

**Down Coordinate:**

```math
down = altitude_(ref)-altitude
```

Reference: Farrell, J. A., & Barth, M. (1999). *The Global Positioning System and Inertial Navigation*. McGraw-Hill Education.

### Aircraft Velocity Components (u, v, w)
Aircraft velocity components are calculated using the following formulas:

* X Direction Velocity Component (u):
```math
𝑢 = 𝑉 ⋅ cos(𝛼) ⋅ cos(𝛽)
```

* Y Direction Velocity Component (v):
```math
u=V⋅cos(α)⋅cos(β)
```

* Z Direction Velocity Component (w):
```math
𝑤=𝑉⋅sin(𝛼)⋅cos(𝛽)
```
Reference: Etkin, B., & Reid, L. D. (1996). Dynamics of Flight: Stability and Control. John Wiley & Sons.
