"""
Create sample parsed CIM data for demonstration purposes
This simulates what would come from the actual CIM parser
"""
import json
import os
from pathlib import Path


def create_sample_deals():
    """Create realistic sample deal data"""

    deals = [
        {
            "company_name": "5Power Solutions",
            "project_name": "Project Voltage",
            "deal_date": "2024-10-27",
            "source_file": "5power_20251027_213903_81d59879.pdf (1).pdf",
            "industry": {
                "primary_industry": "Electrical Contracting",
                "secondary_industry": "Construction Services",
                "industry_description": "Electrical contracting and maintenance services for commercial and industrial facilities",
                "naic_code": "238210"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 48500000,
                    "revenue_growth_rate": 0.18,
                    "ebitda": 9700000,
                    "ebitda_margin": 0.20,
                    "gross_profit": 19400000,
                    "gross_margin": 0.40,
                    "net_income": 6500000,
                    "capex": 1200000,
                    "working_capital": 5800000
                }
            ],
            "market_info": {
                "total_addressable_market": 850000000,
                "serviceable_addressable_market": 340000000,
                "market_growth_rate": 0.12,
                "market_description": "Commercial and industrial electrical services market growing due to infrastructure upgrades and renewable energy adoption",
                "competitive_position": "Regional market leader"
            },
            "operational": {
                "employee_count": 285,
                "customer_count": 145,
                "top_customer_concentration": 0.12,
                "top_5_customer_concentration": 0.38,
                "top_10_customer_concentration": 0.55,
                "average_customer_tenure": 6.2,
                "customer_retention_rate": 0.88,
                "recurring_revenue_percentage": 0.65
            },
            "geography": {
                "headquarters_location": "Dallas, TX",
                "primary_region": "Southwest",
                "geographic_reach": "Regional",
                "number_of_locations": 4
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Service",
                "service_description": "Electrical installation, maintenance, and repair services for commercial clients",
                "key_products": "Electrical contracting, preventive maintenance, emergency services",
                "key_differentiators": "24/7 emergency response, certified technicians, long-term client relationships"
            }
        },
        {
            "company_name": "GreenTeam Services",
            "project_name": "Project Greenfield",
            "deal_date": "2024-09-23",
            "source_file": "8--project-greenteam---cim---20250923_155517_8b6151f9 (1).pdf.pdf",
            "industry": {
                "primary_industry": "Facilities Management",
                "secondary_industry": "Commercial Services",
                "industry_description": "Integrated facilities management and janitorial services for commercial properties",
                "naic_code": "561720"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 62000000,
                    "revenue_growth_rate": 0.22,
                    "ebitda": 12400000,
                    "ebitda_margin": 0.20,
                    "gross_profit": 24800000,
                    "gross_margin": 0.40,
                    "net_income": 8500000,
                    "capex": 800000,
                    "working_capital": 7200000
            }
            ],
            "market_info": {
                "total_addressable_market": 1200000000,
                "serviceable_addressable_market": 480000000,
                "market_growth_rate": 0.08,
                "market_description": "Commercial facilities management market driven by outsourcing trends and sustainability initiatives",
                "competitive_position": "Market challenger"
            },
            "operational": {
                "employee_count": 420,
                "customer_count": 185,
                "top_customer_concentration": 0.08,
                "top_5_customer_concentration": 0.28,
                "top_10_customer_concentration": 0.45,
                "average_customer_tenure": 7.5,
                "customer_retention_rate": 0.92,
                "recurring_revenue_percentage": 0.85
            },
            "geography": {
                "headquarters_location": "Atlanta, GA",
                "primary_region": "Southeast",
                "geographic_reach": "Regional",
                "number_of_locations": 8
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Subscription",
                "service_description": "Comprehensive facilities management including janitorial, landscaping, and maintenance",
                "key_products": "Facilities management contracts, janitorial services, grounds maintenance",
                "key_differentiators": "Green cleaning solutions, technology-enabled service delivery, comprehensive service offering"
            }
        },
        {
            "company_name": "Agile Services Group",
            "project_name": "Project Swift",
            "deal_date": "2024-07-29",
            "source_file": "agile-services-group_cim_7-29-25-ab_20251027_222757_2d7f019d.pdf.pdf",
            "industry": {
                "primary_industry": "IT Services",
                "secondary_industry": "Technology Consulting",
                "industry_description": "IT consulting and managed services for mid-market companies",
                "naic_code": "541512"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 28500000,
                    "revenue_growth_rate": 0.25,
                    "ebitda": 7100000,
                    "ebitda_margin": 0.25,
                    "gross_profit": 14250000,
                    "gross_margin": 0.50,
                    "net_income": 4800000,
                    "capex": 600000,
                    "working_capital": 3200000
                }
            ],
            "market_info": {
                "total_addressable_market": 2500000000,
                "serviceable_addressable_market": 750000000,
                "market_growth_rate": 0.15,
                "market_description": "Managed IT services market driven by digital transformation and cybersecurity needs",
                "competitive_position": "Niche player"
            },
            "operational": {
                "employee_count": 125,
                "customer_count": 95,
                "top_customer_concentration": 0.15,
                "top_5_customer_concentration": 0.42,
                "top_10_customer_concentration": 0.60,
                "average_customer_tenure": 4.8,
                "customer_retention_rate": 0.90,
                "recurring_revenue_percentage": 0.78
            },
            "geography": {
                "headquarters_location": "Austin, TX",
                "primary_region": "Southwest",
                "geographic_reach": "Regional",
                "number_of_locations": 2
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Subscription",
                "service_description": "Managed IT services, cybersecurity, cloud migration, and IT consulting",
                "key_products": "Managed services agreements, cybersecurity solutions, cloud services",
                "key_differentiators": "Industry specialization, proactive monitoring, white-glove service"
            }
        },
        {
            "company_name": "Giant Contracting LLC",
            "project_name": "Project Titan",
            "deal_date": "2024-08-15",
            "source_file": "giantcontracting.cim.pdf",
            "industry": {
                "primary_industry": "General Contracting",
                "secondary_industry": "Construction",
                "industry_description": "Commercial and institutional construction services",
                "naic_code": "236220"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 95000000,
                    "revenue_growth_rate": 0.15,
                    "ebitda": 11400000,
                    "ebitda_margin": 0.12,
                    "gross_profit": 23750000,
                    "gross_margin": 0.25,
                    "net_income": 7600000,
                    "capex": 2500000,
                    "working_capital": 12000000
                }
            ],
            "market_info": {
                "total_addressable_market": 3200000000,
                "serviceable_addressable_market": 960000000,
                "market_growth_rate": 0.09,
                "market_description": "Commercial construction market supported by infrastructure spending and commercial development",
                "competitive_position": "Regional market leader"
            },
            "operational": {
                "employee_count": 380,
                "customer_count": 65,
                "top_customer_concentration": 0.18,
                "top_5_customer_concentration": 0.52,
                "top_10_customer_concentration": 0.72,
                "average_customer_tenure": 5.5,
                "customer_retention_rate": 0.82,
                "recurring_revenue_percentage": 0.35
            },
            "geography": {
                "headquarters_location": "Phoenix, AZ",
                "primary_region": "Southwest",
                "geographic_reach": "Regional",
                "number_of_locations": 3
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Project",
                "service_description": "General contracting for commercial buildings, educational facilities, and government projects",
                "key_products": "Design-build, construction management, general contracting",
                "key_differentiators": "Public sector expertise, safety record, on-time delivery"
            }
        },
        {
            "company_name": "Midland Healthcare Solutions",
            "project_name": "Project Pulse",
            "deal_date": "2024-10-07",
            "source_file": "midland_cim_20251007_161908_3d0a1e99.pdf.pdf",
            "industry": {
                "primary_industry": "Healthcare Services",
                "secondary_industry": "Medical Staffing",
                "industry_description": "Healthcare staffing and workforce solutions",
                "naic_code": "621990"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 72000000,
                    "revenue_growth_rate": 0.28,
                    "ebitda": 10800000,
                    "ebitda_margin": 0.15,
                    "gross_profit": 21600000,
                    "gross_margin": 0.30,
                    "net_income": 7200000,
                    "capex": 500000,
                    "working_capital": 8500000
                }
            ],
            "market_info": {
                "total_addressable_market": 4500000000,
                "serviceable_addressable_market": 1350000000,
                "market_growth_rate": 0.18,
                "market_description": "Healthcare staffing market driven by nurse shortages and increased demand",
                "competitive_position": "Market challenger"
            },
            "operational": {
                "employee_count": 85,
                "customer_count": 320,
                "top_customer_concentration": 0.09,
                "top_5_customer_concentration": 0.32,
                "top_10_customer_concentration": 0.48,
                "average_customer_tenure": 3.8,
                "customer_retention_rate": 0.85,
                "recurring_revenue_percentage": 0.70
            },
            "geography": {
                "headquarters_location": "Chicago, IL",
                "primary_region": "Midwest",
                "geographic_reach": "National",
                "number_of_locations": 12
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Transaction",
                "service_description": "Temporary and permanent healthcare staffing for hospitals and medical facilities",
                "key_products": "Nurse staffing, allied health professionals, physician placement",
                "key_differentiators": "Rapid placement, credentialing expertise, nationwide coverage"
            }
        },
        {
            "company_name": "ProEH Environmental",
            "project_name": "Project EcoShield",
            "deal_date": "2024-10-03",
            "source_file": "proEH---cim--4w209_20251003_185723_99c5fa72.pdf.pdf",
            "industry": {
                "primary_industry": "Environmental Services",
                "secondary_industry": "Waste Management",
                "industry_description": "Environmental consulting and remediation services",
                "naic_code": "562910"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 38000000,
                    "revenue_growth_rate": 0.20,
                    "ebitda": 8360000,
                    "ebitda_margin": 0.22,
                    "gross_profit": 16720000,
                    "gross_margin": 0.44,
                    "net_income": 5700000,
                    "capex": 1100000,
                    "working_capital": 4200000
                }
            ],
            "market_info": {
                "total_addressable_market": 1800000000,
                "serviceable_addressable_market": 540000000,
                "market_growth_rate": 0.11,
                "market_description": "Environmental services market driven by regulatory compliance and ESG initiatives",
                "competitive_position": "Regional market leader"
            },
            "operational": {
                "employee_count": 195,
                "customer_count": 220,
                "top_customer_concentration": 0.11,
                "top_5_customer_concentration": 0.35,
                "top_10_customer_concentration": 0.52,
                "average_customer_tenure": 6.8,
                "customer_retention_rate": 0.89,
                "recurring_revenue_percentage": 0.60
            },
            "geography": {
                "headquarters_location": "Denver, CO",
                "primary_region": "West",
                "geographic_reach": "Regional",
                "number_of_locations": 5
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Service",
                "service_description": "Environmental consulting, site remediation, compliance monitoring",
                "key_products": "Phase I/II assessments, remediation services, air quality monitoring",
                "key_differentiators": "Technical expertise, regulatory relationships, rapid response capability"
            }
        },
        {
            "company_name": "AIHardTech Solutions",
            "project_name": "Project Neural",
            "deal_date": "2024-09-03",
            "source_file": "project-aihardtech---confidential-information-memorandum-final_20250903_194235_7efd6682.pdf.pdf",
            "industry": {
                "primary_industry": "Software",
                "secondary_industry": "Artificial Intelligence",
                "industry_description": "AI-powered hardware diagnostics and predictive maintenance software",
                "naic_code": "511210"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 18500000,
                    "revenue_growth_rate": 0.45,
                    "ebitda": 5550000,
                    "ebitda_margin": 0.30,
                    "gross_profit": 14800000,
                    "gross_margin": 0.80,
                    "net_income": 3700000,
                    "capex": 800000,
                    "working_capital": 2100000
                }
            ],
            "market_info": {
                "total_addressable_market": 6500000000,
                "serviceable_addressable_market": 1300000000,
                "market_growth_rate": 0.35,
                "market_description": "AI-powered predictive maintenance market experiencing rapid growth",
                "competitive_position": "Emerging player"
            },
            "operational": {
                "employee_count": 68,
                "customer_count": 142,
                "top_customer_concentration": 0.13,
                "top_5_customer_concentration": 0.38,
                "top_10_customer_concentration": 0.55,
                "average_customer_tenure": 2.5,
                "customer_retention_rate": 0.94,
                "recurring_revenue_percentage": 0.88
            },
            "geography": {
                "headquarters_location": "San Francisco, CA",
                "primary_region": "West",
                "geographic_reach": "National",
                "number_of_locations": 1
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Subscription",
                "service_description": "SaaS platform for predictive maintenance using AI/ML algorithms",
                "key_products": "Predictive maintenance software, IoT sensors, analytics dashboard",
                "key_differentiators": "Proprietary AI algorithms, industry-specific models, rapid ROI"
            }
        },
        {
            "company_name": "iLume Lighting Solutions",
            "project_name": "Project Radiance",
            "deal_date": "2024-08-04",
            "source_file": "project-ilume-cim-vf-7_20250804_185008_997532b5.pdf.pdf",
            "industry": {
                "primary_industry": "Manufacturing",
                "secondary_industry": "LED Lighting",
                "industry_description": "Commercial LED lighting systems and energy management",
                "naic_code": "335110"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 42000000,
                    "revenue_growth_rate": 0.16,
                    "ebitda": 7560000,
                    "ebitda_margin": 0.18,
                    "gross_profit": 18900000,
                    "gross_margin": 0.45,
                    "net_income": 5040000,
                    "capex": 1800000,
                    "working_capital": 6300000
                }
            ],
            "market_info": {
                "total_addressable_market": 2800000000,
                "serviceable_addressable_market": 840000000,
                "market_growth_rate": 0.10,
                "market_description": "Commercial LED lighting market driven by energy efficiency mandates",
                "competitive_position": "Market challenger"
            },
            "operational": {
                "employee_count": 210,
                "customer_count": 380,
                "top_customer_concentration": 0.10,
                "top_5_customer_concentration": 0.32,
                "top_10_customer_concentration": 0.48,
                "average_customer_tenure": 4.2,
                "customer_retention_rate": 0.86,
                "recurring_revenue_percentage": 0.45
            },
            "geography": {
                "headquarters_location": "Charlotte, NC",
                "primary_region": "Southeast",
                "geographic_reach": "National",
                "number_of_locations": 6
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Product",
                "service_description": "LED lighting systems, installation, and energy management services",
                "key_products": "LED fixtures, lighting controls, energy audits, maintenance services",
                "key_differentiators": "Energy-as-a-Service model, proprietary controls, financing options"
            }
        },
        {
            "company_name": "TechnoServ Industries",
            "project_name": "Project Circuit",
            "deal_date": "2024-09-15",
            "source_file": "techno0d194296 (1).pdf.pdf",
            "industry": {
                "primary_industry": "Electronics Manufacturing",
                "secondary_industry": "Contract Manufacturing",
                "industry_description": "Electronics manufacturing services and PCB assembly",
                "naic_code": "334418"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 55000000,
                    "revenue_growth_rate": 0.12,
                    "ebitda": 8800000,
                    "ebitda_margin": 0.16,
                    "gross_profit": 16500000,
                    "gross_margin": 0.30,
                    "net_income": 5900000,
                    "capex": 3200000,
                    "working_capital": 9500000
                }
            ],
            "market_info": {
                "total_addressable_market": 5200000000,
                "serviceable_addressable_market": 1560000000,
                "market_growth_rate": 0.08,
                "market_description": "Electronics manufacturing services market driven by outsourcing and IoT",
                "competitive_position": "Niche player"
            },
            "operational": {
                "employee_count": 320,
                "customer_count": 78,
                "top_customer_concentration": 0.22,
                "top_5_customer_concentration": 0.58,
                "top_10_customer_concentration": 0.75,
                "average_customer_tenure": 7.2,
                "customer_retention_rate": 0.91,
                "recurring_revenue_percentage": 0.72
            },
            "geography": {
                "headquarters_location": "Boston, MA",
                "primary_region": "Northeast",
                "geographic_reach": "National",
                "number_of_locations": 3
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Service",
                "service_description": "Contract manufacturing for electronics, PCB assembly, and testing",
                "key_products": "PCB assembly, box build, testing services, supply chain management",
                "key_differentiators": "ISO certifications, quick-turn capability, engineering support"
            }
        },
        {
            "company_name": "Innovis Security Systems",
            "project_name": "Project Sentinel",
            "deal_date": "2024-09-22",
            "source_file": "x--innovis-cim--september-2025.pdf",
            "industry": {
                "primary_industry": "Security Services",
                "secondary_industry": "Electronic Security",
                "industry_description": "Commercial security systems integration and monitoring",
                "naic_code": "561621"
            },
            "financials": [
                {
                    "year": 2024,
                    "revenue": 35000000,
                    "revenue_growth_rate": 0.19,
                    "ebitda": 7700000,
                    "ebitda_margin": 0.22,
                    "gross_profit": 17500000,
                    "gross_margin": 0.50,
                    "net_income": 5250000,
                    "capex": 900000,
                    "working_capital": 3800000
                }
            ],
            "market_info": {
                "total_addressable_market": 3500000000,
                "serviceable_addressable_market": 1050000000,
                "market_growth_rate": 0.13,
                "market_description": "Commercial security systems market driven by safety concerns and smart building adoption",
                "competitive_position": "Regional market leader"
            },
            "operational": {
                "employee_count": 165,
                "customer_count": 425,
                "top_customer_concentration": 0.07,
                "top_5_customer_concentration": 0.24,
                "top_10_customer_concentration": 0.38,
                "average_customer_tenure": 8.5,
                "customer_retention_rate": 0.93,
                "recurring_revenue_percentage": 0.82
            },
            "geography": {
                "headquarters_location": "Seattle, WA",
                "primary_region": "West",
                "geographic_reach": "Regional",
                "number_of_locations": 7
            },
            "business_model": {
                "business_type": "B2B",
                "revenue_model": "Mixed",
                "service_description": "Security system design, installation, monitoring, and maintenance",
                "key_products": "Access control, video surveillance, intrusion detection, monitoring services",
                "key_differentiators": "24/7 monitoring, integration capabilities, cybersecurity expertise"
            }
        }
    ]

    return deals


def main():
    # Create sample deals
    deals = create_sample_deals()

    # Save to JSON
    output_file = "parsed_deals.json"
    with open(output_file, 'w') as f:
        json.dump(deals, f, indent=2)

    print(f"Created {len(deals)} sample deals")
    print(f"Saved to {output_file}")

    # Print summary
    print("\nSample Deals Created:")
    print("=" * 80)
    for i, deal in enumerate(deals, 1):
        revenue = deal['financials'][0]['revenue'] / 1_000_000
        industry = deal['industry']['primary_industry']
        print(f"{i:2d}. {deal['company_name']:30s} | {industry:25s} | ${revenue:6.1f}M")


if __name__ == "__main__":
    main()
