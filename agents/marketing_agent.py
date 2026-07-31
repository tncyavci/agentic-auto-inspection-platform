from schemas.models import VehicleInspectionReport, ValuationResult, ListingDraft, PaintDamageCondition

class MarketingListingAgent:
    """
    Sub-Agent 3: Generates SEO-optimized listing titles, marketing copy, and key features.
    """
    def generate_listing_draft(self, report: VehicleInspectionReport, valuation: ValuationResult) -> ListingDraft:
        # Detect key condition highlights
        damage_dict = report.body_damage.model_dump()
        replaced_count = sum(1 for val in damage_dict.values() if val == PaintDamageCondition.REPLACED.value)
        painted_count = sum(1 for val in damage_dict.values() if val in [PaintDamageCondition.PAINTED.value, PaintDamageCondition.LOCAL_PAINTED.value])

        condition_summary = "Hatasız / Boyasız"
        if replaced_count > 0:
            condition_summary = f"{replaced_count} Parça Değişenli"
        elif painted_count > 0:
            condition_summary = f"{painted_count} Parça Boyalı"

        title = f"{report.year} {report.brand} {report.model} - {report.kilometers:,} KM - {condition_summary}".replace(",", ".")

        description_lines = [
            f"🚗 **Araç Marka & Model:** {report.brand} {report.model} ({report.year})",
            f"📏 **Kilometre:** {report.kilometers:,} KM",
            f"⚙️ **Motor & Şanzıman:** {report.engine_displacement_cc} cc, {report.horsepower_hp} HP - {report.transmission.value}",
            f"⛽ **Yakıt Tipi:** {report.fuel_type.value}",
            f"🎨 **Renk:** {report.color}",
            f"📊 **Motor Sağlık Skoru:** %{report.engine_health.engine_score:.1f}",
            "",
            f"🛠️ **Ekspertiz Durumu:** {condition_summary}",
            f"• Kaput: {report.body_damage.bonnet.value}",
            f"• Tavan: {report.body_damage.roof.value}",
            f"• Tamponlar: Ön ({report.body_damage.front_bumper.value}), Arka ({report.body_damage.rear_bumper.value})",
            "",
            f"💡 **İncelenmiş & Onaylanmış İlan:** Yapay Zeka Ekspertiz ve Değerleme sistemi tarafından doğrulanmıştır."
        ]
        description = "\n".join(description_lines)

        features = [
            f"{report.fuel_type.value} & {report.transmission.value}",
            f"{report.engine_health.engine_score}% Motor Sağlık Skoru",
            f"{condition_summary} Kaporta",
            f"Piyasa Analizli Doğru Fiyatlama"
        ]

        seo_tags = [
            report.brand.lower(),
            report.model.lower().replace(" ", "-"),
            f"{report.year}-{report.brand.lower()}",
            "ikinci-el-araba",
            "ekspertizli-arac"
        ]

        return ListingDraft(
            report_id=report.report_id,
            title=title[:100],
            description=description,
            suggested_price_tl=valuation.estimated_market_value_tl,
            key_features=features,
            seo_tags=seo_tags
        )

marketing_agent = MarketingListingAgent()
