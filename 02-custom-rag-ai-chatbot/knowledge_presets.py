"""
Built-in multi-tenant business knowledge base presets for:
  1. Apex Dental Studio (Luxury Cosmetic & Family Dentistry)
  2. Skyline Realty (Luxury Residential & Penthouse Brokerage)
"""

from typing import Dict, List

PRESET_TENANTS: Dict[str, Dict] = {
    "apex_dental": {
        "id": "apex_dental",
        "name": "Apex Dental Studio",
        "tagline": "Luxury Cosmetic & Preventive Dentistry · Austin, TX",
        "accent": "#0ea5e9",
        "welcome": (
            "Welcome to Apex Dental Studio! I can answer questions about our cosmetic treatments, "
            "pricing, insurance, hours, or help you book a consultation."
        ),
        "sample_questions": [
            "How much do porcelain veneers and Invisalign cost?",
            "What are your clinic hours and emergency care options?",
            "Do you accept dental insurance or offer payment plans?",
            "I'd like to book a smile consultation this week",
        ],
        "documents": [
            {
                "source": "Apex Dental — Treatments & Pricing Guide",
                "content": (
                    "Apex Dental Studio offers transparent pricing for all cosmetic and preventive care. "
                    "Comprehensive New Patient Exam & 3D Digital Scan is $149 (waived with most PPO insurance plans). "
                    "Zoom! In-Office Teeth Whitening is $495 for a 60-minute session. "
                    "Invisalign Clear Aligners range from $3,800 to $5,800 depending on case complexity, with 0% APR financing starting at $145/month. "
                    "Custom Porcelain Veneers are $1,450 per tooth (smile makeover packages of 6+ veneers include complimentary whitening and digital smile preview). "
                    "Single-tooth Dental Implants (titanium post + custom crown) start at $3,400."
                ),
            },
            {
                "source": "Apex Dental — Hours, Location & Emergency Care",
                "content": (
                    "Apex Dental Studio is located at 420 Congress Ave, Suite 300, Austin, TX 78701, with complimentary validated garage parking. "
                    "Clinic hours are Monday through Friday from 8:00 AM to 6:30 PM, and Saturday from 9:00 AM to 3:00 PM (closed Sundays). "
                    "We reserve dedicated same-day slots every morning for dental emergencies such as severe toothaches, chipped teeth, or lost crowns."
                ),
            },
            {
                "source": "Apex Dental — Insurance & Financing Policy",
                "content": (
                    "We are in-network with Delta Dental PPO, Cigna Radius, Aetna PPO, and MetLife PDP Plus, and we electronically file out-of-network PPO claims on your behalf. "
                    "For uninsured patients, our Apex Wellness Membership is $39/month and covers 2 annual cleanings, exams, digital X-rays, and 15% off all cosmetic and restorative treatments. "
                    "We also offer 12-month 0% APR financing through CareCredit and Cherry."
                ),
            },
            {
                "source": "Apex Dental — Booking & Cancellation Policy",
                "content": (
                    "New patients can book a complimentary 15-minute cosmetic smile assessment or a full exam directly through our concierge assistant. "
                    "We ask for 24 hours' notice for rescheduling; appointments canceled with less than 24 hours' notice may incur a $50 fee. "
                    "After you share your name, email/phone, and preferred time window, our patient coordinator confirms your exact slot within 15 minutes during business hours."
                ),
            },
        ],
    },
    "skyline_realty": {
        "id": "skyline_realty",
        "name": "Skyline Realty",
        "tagline": "Luxury Penthouses & Waterfront Residences · Miami, FL",
        "accent": "#8b5cf6",
        "welcome": (
            "Hello from Skyline Realty! Ask me about our active Brickell & Miami Beach listings, "
            "buyer/seller fees, HOA details, or schedule a private property tour."
        ),
        "sample_questions": [
            "What luxury penthouses or waterfront condos are currently available?",
            "What are your buyer and seller commission structures?",
            "How does financing and closing work for international buyers?",
            "I want to schedule a private viewing for the Brickell Penthouse",
        ],
        "documents": [
            {
                "source": "Skyline Realty — Featured Active Listings (Q4)",
                "content": (
                    "1) The Aurelia Penthouse (Brickell Key): 4 Bed / 4.5 Bath, 4,150 sq ft + 1,200 sq ft wraparound terrace, private elevator, listed at $4,850,000. Monthly HOA is $3,200 including valet, spa, and yacht slip access. "
                    "2) Ocean Crest Residence #2204 (South of Fifth, Miami Beach): 3 Bed / 3.5 Bath, 2,780 sq ft direct oceanfront, listed at $3,150,000. Monthly HOA is $2,150. "
                    "3) Coconut Grove Modern Villa: 5 Bed / 5.5 Bath, 5,400 sq ft with resort pool and smart home automation, listed at $5,600,000."
                ),
            },
            {
                "source": "Skyline Realty — Advisory Fees & Seller Marketing",
                "content": (
                    "Skyline Realty operates as a full-service luxury brokerage. Standard seller listing commission is 5% total (2.5% listing brokerage, 2.5% cooperating buyer's brokerage), with tailored structures available for portfolios above $8M. "
                    "Every exclusive listing includes architectural 4K drone cinematography, 3D Matterport virtual tour, global syndication across Mansion Global & Financial Times, and private broker-preview events."
                ),
            },
            {
                "source": "Skyline Realty — Private Viewings & Buyer Requirements",
                "content": (
                    "Private showings are available 7 days a week from 9:00 AM to 7:00 PM by appointment, with live 4K FaceTime/Zoom walkthroughs available for out-of-state and international buyers. "
                    "For properties above $3M, a proof of funds letter or mortgage pre-approval is requested prior to in-person entry. "
                    "Typical cash closings complete in 14–21 days; financed closings take 30–45 days."
                ),
            },
            {
                "source": "Skyline Realty — International Buyer & Financing Desk",
                "content": (
                    "Over 40% of our transactions involve international buyers from Europe, Latin America, and Canada. "
                    "Our preferred private banking partners offer foreign national jumbo mortgages with 30–35% down payment and competitive fixed/ARM rates. "
                    "We coordinate directly with real estate attorneys for LLC structuring, FIRPTA compliance, and remote closing."
                ),
            },
        ],
    },
}


def get_preset_list() -> List[Dict]:
    return [
        {
            "id": t["id"],
            "name": t["name"],
            "tagline": t["tagline"],
            "accent": t["accent"],
            "welcome": t["welcome"],
            "sample_questions": t["sample_questions"],
            "doc_count": len(t["documents"]),
        }
        for t in PRESET_TENANTS.values()
    ]
