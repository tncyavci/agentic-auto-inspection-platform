import streamlit as st
import json
import httpx

st.set_page_config(
    page_title="Human-in-the-Loop Moderation | Automotive AI",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Human-in-the-Loop (HITL) Moderation Dashboard")
st.markdown("**Agentic Automotive Inspection & Listing Automation Platform**")
st.caption("AI tarafından incelenip ek değerlendirme gerektiren araç ilanlarını inceleyin ve onaylayın.")

API_BASE_URL = "http://localhost:8000/api/v1"

# Sidebar status
st.sidebar.header("⚙️ Sistem Durumu")
try:
    resp = httpx.get("http://localhost:8000/health", timeout=2.0)
    if resp.status_code == 200:
        st.sidebar.success("Backend API: Bağlı (Healthy)")
    else:
        st.sidebar.warning("Backend API: Yanıt Yok")
except Exception:
    st.sidebar.info("Backend API Simülasyon Modu (Local Mock)")

st.sidebar.markdown("---")
st.sidebar.markdown("### 📊 Operasyon Metrikleri")
st.sidebar.metric(label="Otomatik Onay Oranı", value="%78.4", delta="+3.2%")
st.sidebar.metric(label="Ort. İnceleme Süresi", value="1.4 dk", delta="-0.8 dk")

# Main content
st.header("📋 Moderasyon Kuyruğu (Pending Reviews)")

# Sample Mock Item for Demo UI
sample_flagged_item = {
    "report_id": "REP-2026-9921",
    "overall_confidence_score": 0.72,
    "action": "ROUTED_TO_HITL",
    "safety_checks_passed": False,
    "flagged_reasons": [
        "Motorda Yağ veya Sıvı Kaçağı Tespit Edildi",
        "Yüksek Yıllık Kilometre Kullanımı: 58,000 KM/yıl"
    ],
    "inspection_report": {
        "brand": "BMW",
        "model": "320i",
        "year": 2021,
        "kilometers": 116000,
        "color": "Siyah",
        "fuel_type": "Benzin",
        "transmission": "Otomatik",
        "engine_health": {
            "engine_score": 82.0,
            "oil_leak": True,
            "coolant_leak": False
        },
        "body_damage": {
            "bonnet": "Orjinal",
            "roof": "Orjinal",
            "left_front_fender": "Boyalı",
            "right_front_fender": "Değişen"
        }
    },
    "valuation": {
        "estimated_market_value_tl": 1620000.0,
        "min_suggested_price_tl": 1539000.0,
        "max_suggested_price_tl": 1701000.0,
        "deduction_details": {
            "mileage_deduction_tl": 174000.0,
            "body_damage_deduction_tl": 63000.0,
            "engine_deduction_tl": 64000.0
        }
    },
    "listing_draft": {
        "title": "2021 BMW 320i - 116.000 KM - 1 Parça Değişenli / 1 Parça Boyalı",
        "suggested_price_tl": 1620000.0
    }
}

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🔍 Araç & Ekspertiz Özeti")
    ir = sample_flagged_item["inspection_report"]
    st.write(f"**Marka / Model:** {ir['brand']} {ir['model']} ({ir['year']})")
    st.write(f"**Kilometre:** {ir['kilometers']:,} KM".replace(",", "."))
    st.write(f"**Motor Skoru:** %{ir['engine_health']['engine_score']}")
    
    st.warning("⚠️ **Bayraklanan Risk Nedenleri:**")
    for reason in sample_flagged_item["flagged_reasons"]:
        st.write(f"• {reason}")
        
    st.markdown("**Kaporta Hasar Haritası:**")
    st.json(ir["body_damage"])

with col2:
    st.subheader("💡 AI İlan & Fiyat Önerisi")
    val = sample_flagged_item["valuation"]
    st.info(f"**AI Tahmini Piyasa Değeri:** {val['estimated_market_value_tl']:,.2f} TL".replace(",", "."))
    st.write(f"Önerilen Fiyat Aralığı: {val['min_suggested_price_tl']:,.2f} TL - {val['max_suggested_price_tl']:,.2f} TL".replace(",", "."))
    
    st.markdown("**Fiyat Düşüş Detayları (MCP Valuation):**")
    st.json(val["deduction_details"])
    
    st.subheader("✍️ Moderatör Kararı")
    final_price = st.number_input("Onaylanan Fiyat (TL)", value=float(val['estimated_market_value_tl']), step=10000.0)
    comments = st.text_area("Moderatör Notları", value="Motor yağ kaçağı servise bildirildi, fiyat revize edildi.")
    
    btn_approve, btn_reject = st.columns(2)
    with btn_approve:
        if st.button("✅ İlanı Onayla & Yayınla", type="primary", use_container_width=True):
            st.balloons()
            st.success(f"İlan {final_price:,.2f} TL fiyatı ile onaylandı ve n8n webhook'a gönderildi!".replace(",", "."))
            
    with btn_reject:
        if st.button("❌ İlanı Reddet", use_container_width=True):
            st.error("İlan reddedildi ve satıcıya bildirim gönderildi.")
