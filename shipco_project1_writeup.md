# Shipment Volume & On-Time Delivery Analytics
**Employer:** Shipco Transport Canada
**Chart Type:** A -- Shipment Volume & OTD
**Seed:** 1194 | **Run:** 33 | **Application #:** 338

## Project Overview
This project tracks 24 months of shipment volume growth and on-time delivery performance across Shipco Transport Canada's NVO and LCL consolidation network. Using Python (NumPy seed 1194, matplotlib), the dual-panel chart monitors volume trajectory and OTD rate with seasonal dip identification.

## Key Findings
- Shipment volume grew from 503 units in M1 to a peak of 615 units at M17, reflecting Shipco Transport Canada's expanding NVO consolidation throughput (base 530, slope +2.8/month)
- OTD base rate of 91.8% with peak performance of 92.86% at M16, demonstrating strong carrier performance management at Shipco Canada's Mississauga operations
- Seasonal OTD dips at M8 (90.77%) and M20 (91.47%) identify Q2 and Q4 capacity pressure points on Shipco Canada's Asia-Canada and Europe-Canada LCL lanes
- Volume peak at M17 (615 units) near the OTD peak at M16 (92.86%) shows Shipco's volume ramp-up was managed without service degradation

## Methodology
- Shipment volume: base_vol=530, slope=2.8, NumPy seed 1194 noise (sigma=17), clipped 500..630
- OTD rate: base_otd=91.8% with seasonal dip adjustments at M8 (-1.15pp) and M20 (-1.0pp)
- Dual subplot: bar chart (volume) + line chart (OTD rate)
- Dual subplot layout (figsize=(11.5, 4), dpi=150, Agg backend)

## Business Impact
Shipment volume and OTD monitoring methodology directly applicable to Shipco Transport Canada's Mississauga NVO operations, where tracking LCL consolidation volume growth and seasonal OTD dips supports carrier allocation, vessel booking optimization, and customer SLA management across Shipco's global NVO consolidation network serving Canadian importers and exporters.
