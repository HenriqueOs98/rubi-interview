"""
CIM Similarity Engine - Find comparable deals based on multi-dimensional similarity
"""
import numpy as np
from typing import Dict, List, Tuple, Any, Optional
from database import DealDatabase
from dataclasses import dataclass
import math


@dataclass
class SimilarityResult:
    """Result of a similarity comparison"""
    deal_id: int
    company_name: str
    overall_score: float
    component_scores: Dict[str, float]
    explanation: List[str]
    deal_data: Dict[str, Any]


class SimilarityEngine:
    """
    Multi-dimensional similarity scoring engine for deal comparisons

    Weights for different dimensions:
    - Industry: 25%
    - Financial: 30%
    - Operational: 20%
    - Market: 15%
    - Business Model: 10%
    """

    def __init__(self, db_path: str = "deals.db"):
        self.db_path = db_path
        self.weights = {
            'industry': 0.25,
            'financial': 0.30,
            'operational': 0.20,
            'market': 0.15,
            'business_model': 0.10
        }

    def normalize_value(self, value1: Optional[float], value2: Optional[float],
                       scale: float = 1.0) -> float:
        """
        Calculate normalized similarity between two numerical values
        Returns 1.0 for identical values, decreasing as difference increases
        """
        if value1 is None or value2 is None:
            return 0.5  # Neutral score for missing data

        # Avoid division by zero
        if value1 == 0 and value2 == 0:
            return 1.0

        # Calculate relative difference
        avg = (abs(value1) + abs(value2)) / 2
        if avg == 0:
            return 1.0

        diff = abs(value1 - value2)
        normalized_diff = diff / (avg * scale)

        # Convert to similarity score (closer to 0 difference = higher score)
        similarity = math.exp(-normalized_diff)
        return similarity

    def industry_similarity(self, deal1: Dict[str, Any], deal2: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Calculate industry similarity"""
        score = 0.0
        explanations = []

        ind1 = deal1.get('industry', {})
        ind2 = deal2.get('industry', {})

        if not ind1 or not ind2:
            return 0.5, ["Industry data incomplete"]

        # Primary industry match
        if ind1.get('primary_industry') == ind2.get('primary_industry'):
            score = 1.0
            explanations.append(f"Same primary industry: {ind1.get('primary_industry')}")
        elif ind1.get('primary_industry') and ind2.get('primary_industry'):
            # Check if industries are related (basic keyword matching)
            ind1_words = set(ind1.get('primary_industry', '').lower().split())
            ind2_words = set(ind2.get('primary_industry', '').lower().split())
            common_words = ind1_words & ind2_words

            if common_words:
                score = 0.6
                explanations.append(f"Related industries: {ind1.get('primary_industry')} and {ind2.get('primary_industry')}")
            else:
                score = 0.2
                explanations.append(f"Different industries: {ind1.get('primary_industry')} vs {ind2.get('primary_industry')}")

        return score, explanations

    def financial_similarity(self, deal1: Dict[str, Any], deal2: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Calculate financial similarity based on revenue, EBITDA, margins"""
        explanations = []
        scores = []

        fin1 = deal1.get('financials', [{}])[0] if deal1.get('financials') else {}
        fin2 = deal2.get('financials', [{}])[0] if deal2.get('financials') else {}

        if not fin1 or not fin2:
            return 0.5, ["Financial data incomplete"]

        # Revenue similarity (most important - scale factor of 2)
        revenue_score = self.normalize_value(fin1.get('revenue'), fin2.get('revenue'), scale=2.0)
        scores.append(revenue_score * 0.4)  # 40% weight

        if revenue_score > 0.7:
            r1 = fin1.get('revenue', 0) / 1_000_000
            r2 = fin2.get('revenue', 0) / 1_000_000
            explanations.append(f"Similar revenue scale: ${r1:.1f}M vs ${r2:.1f}M")
        else:
            r1 = fin1.get('revenue', 0) / 1_000_000
            r2 = fin2.get('revenue', 0) / 1_000_000
            explanations.append(f"Different revenue scale: ${r1:.1f}M vs ${r2:.1f}M")

        # EBITDA margin similarity
        ebitda_margin_score = self.normalize_value(
            fin1.get('ebitda_margin'),
            fin2.get('ebitda_margin'),
            scale=1.0
        )
        scores.append(ebitda_margin_score * 0.3)  # 30% weight

        if ebitda_margin_score > 0.7:
            m1 = (fin1.get('ebitda_margin', 0) * 100)
            m2 = (fin2.get('ebitda_margin', 0) * 100)
            explanations.append(f"Similar EBITDA margins: {m1:.1f}% vs {m2:.1f}%")

        # Gross margin similarity
        gross_margin_score = self.normalize_value(
            fin1.get('gross_margin'),
            fin2.get('gross_margin'),
            scale=1.0
        )
        scores.append(gross_margin_score * 0.2)  # 20% weight

        # Revenue growth similarity
        growth_score = self.normalize_value(
            fin1.get('revenue_growth_rate'),
            fin2.get('revenue_growth_rate'),
            scale=1.0
        )
        scores.append(growth_score * 0.1)  # 10% weight

        if growth_score > 0.7:
            g1 = (fin1.get('revenue_growth_rate', 0) * 100)
            g2 = (fin2.get('revenue_growth_rate', 0) * 100)
            explanations.append(f"Similar growth rates: {g1:.1f}% vs {g2:.1f}%")

        final_score = sum(scores) if scores else 0.5
        return final_score, explanations

    def operational_similarity(self, deal1: Dict[str, Any], deal2: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Calculate operational similarity"""
        explanations = []
        scores = []

        ops1 = deal1.get('operational', {})
        ops2 = deal2.get('operational', {})

        if not ops1 or not ops2:
            return 0.5, ["Operational data incomplete"]

        # Employee count similarity
        emp_score = self.normalize_value(
            ops1.get('employee_count'),
            ops2.get('employee_count'),
            scale=2.0
        )
        scores.append(emp_score * 0.3)

        if emp_score > 0.7:
            e1 = ops1.get('employee_count', 0)
            e2 = ops2.get('employee_count', 0)
            explanations.append(f"Similar company size: {e1} vs {e2} employees")

        # Customer concentration similarity
        concentration_score = self.normalize_value(
            ops1.get('top_customer_concentration'),
            ops2.get('top_customer_concentration'),
            scale=1.0
        )
        scores.append(concentration_score * 0.3)

        if concentration_score > 0.7:
            c1 = (ops1.get('top_customer_concentration', 0) * 100)
            c2 = (ops2.get('top_customer_concentration', 0) * 100)
            explanations.append(f"Similar customer concentration: {c1:.1f}% vs {c2:.1f}%")

        # Recurring revenue similarity
        recurring_score = self.normalize_value(
            ops1.get('recurring_revenue_percentage'),
            ops2.get('recurring_revenue_percentage'),
            scale=1.0
        )
        scores.append(recurring_score * 0.25)

        if recurring_score > 0.7:
            rec1 = (ops1.get('recurring_revenue_percentage', 0) * 100)
            rec2 = (ops2.get('recurring_revenue_percentage', 0) * 100)
            explanations.append(f"Similar recurring revenue: {rec1:.1f}% vs {rec2:.1f}%")

        # Customer retention similarity
        retention_score = self.normalize_value(
            ops1.get('customer_retention_rate'),
            ops2.get('customer_retention_rate'),
            scale=0.5
        )
        scores.append(retention_score * 0.15)

        final_score = sum(scores) if scores else 0.5
        return final_score, explanations

    def market_similarity(self, deal1: Dict[str, Any], deal2: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Calculate market similarity"""
        explanations = []
        scores = []

        mkt1 = deal1.get('market_info', {})
        mkt2 = deal2.get('market_info', {})

        if not mkt1 or not mkt2:
            return 0.5, ["Market data incomplete"]

        # TAM similarity
        tam_score = self.normalize_value(
            mkt1.get('total_addressable_market'),
            mkt2.get('total_addressable_market'),
            scale=3.0
        )
        scores.append(tam_score * 0.4)

        if tam_score > 0.7:
            t1 = mkt1.get('total_addressable_market', 0) / 1_000_000
            t2 = mkt2.get('total_addressable_market', 0) / 1_000_000
            explanations.append(f"Similar market size: ${t1:.0f}M vs ${t2:.0f}M TAM")

        # Market growth rate similarity
        growth_score = self.normalize_value(
            mkt1.get('market_growth_rate'),
            mkt2.get('market_growth_rate'),
            scale=1.0
        )
        scores.append(growth_score * 0.4)

        if growth_score > 0.7:
            g1 = (mkt1.get('market_growth_rate', 0) * 100)
            g2 = (mkt2.get('market_growth_rate', 0) * 100)
            explanations.append(f"Similar market growth: {g1:.1f}% vs {g2:.1f}%")

        # Competitive position similarity (text matching)
        pos1 = mkt1.get('competitive_position', '').lower()
        pos2 = mkt2.get('competitive_position', '').lower()

        if pos1 and pos2:
            if pos1 == pos2:
                scores.append(0.2)
                explanations.append(f"Same competitive position: {pos1}")
            elif any(word in pos2 for word in pos1.split()):
                scores.append(0.1)

        final_score = sum(scores) if scores else 0.5
        return final_score, explanations

    def business_model_similarity(self, deal1: Dict[str, Any], deal2: Dict[str, Any]) -> Tuple[float, List[str]]:
        """Calculate business model similarity"""
        explanations = []
        scores = []

        bm1 = deal1.get('business_model', {})
        bm2 = deal2.get('business_model', {})

        if not bm1 or not bm2:
            return 0.5, ["Business model data incomplete"]

        # Business type match (B2B, B2C, etc.)
        if bm1.get('business_type') == bm2.get('business_type'):
            scores.append(0.4)
            explanations.append(f"Same business type: {bm1.get('business_type')}")
        elif bm1.get('business_type') and bm2.get('business_type'):
            scores.append(0.1)

        # Revenue model match
        if bm1.get('revenue_model') == bm2.get('revenue_model'):
            scores.append(0.4)
            explanations.append(f"Same revenue model: {bm1.get('revenue_model')}")
        elif bm1.get('revenue_model') and bm2.get('revenue_model'):
            # Check for partial match
            rm1_words = set(bm1.get('revenue_model', '').lower().split())
            rm2_words = set(bm2.get('revenue_model', '').lower().split())
            if rm1_words & rm2_words:
                scores.append(0.2)

        # Geographic reach similarity
        geo1 = deal1.get('geography', {})
        geo2 = deal2.get('geography', {})

        if geo1.get('geographic_reach') == geo2.get('geographic_reach'):
            scores.append(0.2)
            explanations.append(f"Same geographic reach: {geo1.get('geographic_reach')}")

        final_score = sum(scores) if scores else 0.5
        return final_score, explanations

    def calculate_similarity(self, target_deal: Dict[str, Any],
                           candidate_deal: Dict[str, Any]) -> SimilarityResult:
        """
        Calculate overall similarity between two deals
        """
        # Calculate component scores
        industry_score, industry_exp = self.industry_similarity(target_deal, candidate_deal)
        financial_score, financial_exp = self.financial_similarity(target_deal, candidate_deal)
        operational_score, operational_exp = self.operational_similarity(target_deal, candidate_deal)
        market_score, market_exp = self.market_similarity(target_deal, candidate_deal)
        business_score, business_exp = self.business_model_similarity(target_deal, candidate_deal)

        # Calculate weighted overall score
        overall_score = (
            industry_score * self.weights['industry'] +
            financial_score * self.weights['financial'] +
            operational_score * self.weights['operational'] +
            market_score * self.weights['market'] +
            business_score * self.weights['business_model']
        )

        # Compile component scores
        component_scores = {
            'industry': industry_score,
            'financial': financial_score,
            'operational': operational_score,
            'market': market_score,
            'business_model': business_score
        }

        # Compile explanations
        all_explanations = (
            industry_exp + financial_exp + operational_exp +
            market_exp + business_exp
        )

        return SimilarityResult(
            deal_id=candidate_deal.get('deal_id'),
            company_name=candidate_deal.get('company_name', 'Unknown'),
            overall_score=overall_score,
            component_scores=component_scores,
            explanation=all_explanations,
            deal_data=candidate_deal
        )

    def find_similar_deals(self, target_deal: Dict[str, Any],
                          top_n: int = 5,
                          exclude_deal_id: Optional[int] = None) -> List[SimilarityResult]:
        """
        Find the most similar deals to the target deal

        Args:
            target_deal: The deal to find matches for
            top_n: Number of top matches to return
            exclude_deal_id: Deal ID to exclude from results (e.g., the target deal itself)

        Returns:
            List of SimilarityResult objects, sorted by similarity score
        """
        with DealDatabase(self.db_path) as db:
            all_deals = db.get_all_deals()

        # Calculate similarity for all deals
        results = []
        for candidate in all_deals:
            # Skip if this is the target deal itself
            if exclude_deal_id and candidate.get('deal_id') == exclude_deal_id:
                continue

            similarity = self.calculate_similarity(target_deal, candidate)
            results.append(similarity)

        # Sort by overall score (descending) and return top N
        results.sort(key=lambda x: x.overall_score, reverse=True)
        return results[:top_n]

    def find_similar_deals_by_id(self, target_deal_id: int, top_n: int = 5) -> List[SimilarityResult]:
        """
        Find similar deals given a deal ID in the database
        """
        with DealDatabase(self.db_path) as db:
            target_deal = db.get_deal(target_deal_id)

        if not target_deal:
            raise ValueError(f"Deal with ID {target_deal_id} not found")

        return self.find_similar_deals(target_deal, top_n=top_n, exclude_deal_id=target_deal_id)
