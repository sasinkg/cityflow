
# CityFlow Research Roadmap

## Research Objective

Develop a dynamic urban simulation model that predicts
human activity, population movement, spatial demand,
and the impact of hypothetical urban developments.

## Research Phases

| Notebook | Research Topic | Status |
|---|---|---|
| 001 | Gravity Model | Nearly Complete |
| 002 | Geographic Representation | Planned |
| 003 | Population Modeling | Planned |
| 004 | Activity Demand Generation | Planned |
| 005 | Transportation Networks | Planned |
| 006 | Temporal Modeling | Planned |
| 007 | Trip Chaining | Planned |
| 008 | Dynamic Feedback | Planned |
| 009 | Development Simulation | Planned |
| 010 | Calibration and Validation | Planned |

## 001: Gravity Model

- [x] Spatial interaction theory
- [x] Destination attractiveness
- [x] Population cohorts and preferences
- [x] Travel resistance and distance decay
- [x] Destination choice probabilities
- [x] Origin destination matrices
- [x] Demand conservation
- [x] Counterfactual grocery development
- [x] Accessibility analysis
- [x] Sensitivity analysis
- [x] Experimental findings
- [ ] Extract reusable gravity model engine

## 002: Geographic Representation

- [ ] Obtain Seattle geographic boundaries
- [ ] Study H3 spatial indexing
- [ ] Evaluate spatial resolutions
- [ ] Generate geographic cells
- [ ] Assign destinations to cells
- [ ] Visualize spatial data

## 003: Population Modeling

- [ ] Obtain census and ACS data
- [ ] Map population to geographic cells
- [ ] Model household characteristics
- [ ] Model income distributions
- [ ] Develop population cohorts
- [ ] Validate population conservation

## 004: Activity Demand Generation

- [ ] Define human activity categories
- [ ] Model employment demand
- [ ] Model grocery and retail demand
- [ ] Model education demand
- [ ] Model dining and recreation demand
- [ ] Develop activity frequency distributions
- [ ] Model induced demand

## 005: Transportation Networks

- [ ] Obtain transportation network data
- [ ] Model walking accessibility
- [ ] Model driving accessibility
- [ ] Model cycling accessibility
- [ ] Model public transportation
- [ ] Calculate travel time matrices
- [ ] Develop generalized travel costs
- [ ] Incorporate terrain and weather

## 006: Temporal Modeling

- [ ] Define daily activity schedules
- [ ] Model hourly population distributions
- [ ] Model weekday and weekend differences
- [ ] Model business operating hours
- [ ] Incorporate activity duration
- [ ] Model special events
- [ ] Track population movement over time

## 007: Trip Chaining

- [ ] Model sequential human activities
- [ ] Develop activity transition probabilities
- [ ] Model intermediate destinations
- [ ] Incorporate return journeys
- [ ] Model individual travel constraints
- [ ] Track population in transit
- [ ] Validate temporal population conservation

## 008: Dynamic Feedback

- [ ] Model destination capacity
- [ ] Model transportation congestion
- [ ] Model crowding and waiting times
- [ ] Develop dynamic destination attractiveness
- [ ] Model destination substitution
- [ ] Incorporate behavioral adaptation
- [ ] Evaluate simulation stability

## 009: Development Simulation

- [ ] Simulate new commercial developments
- [ ] Simulate residential developments
- [ ] Simulate office developments
- [ ] Simulate transportation infrastructure
- [ ] Evaluate mixed use development
- [ ] Compare baseline and proposed scenarios
- [ ] Measure accessibility improvements
- [ ] Measure demand redistribution
- [ ] Visualize scenarios using Mapbox GL JS

## 010: Calibration and Validation

- [ ] Identify observed mobility datasets
- [ ] Obtain regional travel survey data
- [ ] Compare predicted and observed travel patterns
- [ ] Calibrate destination attractiveness
- [ ] Calibrate travel decay coefficients
- [ ] Evaluate prediction errors
- [ ] Conduct sensitivity analysis
- [ ] Quantify model uncertainty
- [ ] Validate historical development scenarios
- [ ] Document final research findings

## Long Term Vision

CityFlow should enable researchers, urban planners,
and residents to explore how changes to the built
environment influence human behavior.

The simulator should eventually support:

- Dynamic population density maps
- Hourly urban activity visualization
- Origin destination flows
- Commercial demand forecasting
- Transportation demand forecasting
- Event driven population movement
- Neighborhood accessibility analysis
- Hypothetical development scenarios
- Interactive urban planning experiments

## Research Principles

1. Document assumptions explicitly.
2. Preserve population and demand where appropriate.
3. Separate observed data from synthetic assumptions.
4. Validate models against real world behavior.
5. Quantify uncertainty.
6. Prioritize reproducibility.
7. Develop reusable mathematical components.
8. Increase model complexity incrementally.
9. Avoid presenting uncalibrated results as predictions.

## Current Milestone

Complete Notebook 001 and extract the gravity model
into a reusable Python module.

Begin Notebook 002 using real Seattle geographic data.
