"""
Marketing Campaign Performance Analysis
Author: Eniola Faruq
GitHub: github.com/Peroh123

This project analyses the performance of digital marketing campaigns
across multiple channels including Email, Social Media, Google Ads,
and Content Marketing. It produces key metrics, visualisations, and
actionable insights from raw campaign data.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# ── GENERATE SAMPLE CAMPAIGN DATA ──────────────────────────────────────────
np.random.seed(42)

channels = ['Email', 'Social Media', 'Google Ads', 'Content Marketing']
months = pd.date_range(start='2024-01-01', periods=12, freq='MS')

data = []
for month in months:
    for channel in channels:
        impressions = np.random.randint(10000, 100000)
        ctr = np.random.uniform(0.02, 0.12)
        clicks = int(impressions * ctr)
        conversion_rate = np.random.uniform(0.01, 0.08)
        conversions = int(clicks * conversion_rate)
        spend = np.random.uniform(500, 5000)
        revenue = conversions * np.random.uniform(50, 200)

        data.append({
            'Month': month,
            'Channel': channel,
            'Impressions': impressions,
            'Clicks': clicks,
            'CTR': round(ctr * 100, 2),
            'Conversions': conversions,
            'Conversion_Rate': round(conversion_rate * 100, 2),
            'Spend': round(spend, 2),
            'Revenue': round(revenue, 2),
            'ROI': round((revenue - spend) / spend * 100, 2)
        })

df = pd.DataFrame(data)

# ── KEY METRICS SUMMARY ─────────────────────────────────────────────────────
print("=" * 60)
print("   MARKETING CAMPAIGN PERFORMANCE REPORT")
print("   Period: January 2024 – December 2024")
print("=" * 60)

total_spend = df['Spend'].sum()
total_revenue = df['Revenue'].sum()
total_conversions = df['Conversions'].sum()
overall_roi = (total_revenue - total_spend) / total_spend * 100

print(f"\n📊 OVERALL SUMMARY")
print(f"   Total Spend:       ${total_spend:,.2f}")
print(f"   Total Revenue:     ${total_revenue:,.2f}")
print(f"   Total Conversions: {total_conversions:,}")
print(f"   Overall ROI:       {overall_roi:.1f}%")

print(f"\n📈 PERFORMANCE BY CHANNEL")
channel_summary = df.groupby('Channel').agg(
    Total_Spend=('Spend', 'sum'),
    Total_Revenue=('Revenue', 'sum'),
    Total_Conversions=('Conversions', 'sum'),
    Avg_CTR=('CTR', 'mean'),
    Avg_ROI=('ROI', 'mean')
).round(2)
print(channel_summary.to_string())

best_channel = channel_summary['Avg_ROI'].idxmax()
print(f"\n🏆 Best Performing Channel: {best_channel}")
print(f"   Average ROI: {channel_summary.loc[best_channel, 'Avg_ROI']}%")

# ── VISUALISATIONS ──────────────────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Marketing Campaign Performance Dashboard — 2024',
             fontsize=16, fontweight='bold', y=1.02)

colors = ['#1A4A8E', '#2E86AB', '#A23B72', '#F18F01']

# 1. Monthly Revenue by Channel
ax1 = axes[0, 0]
for i, channel in enumerate(channels):
    channel_data = df[df['Channel'] == channel]
    ax1.plot(channel_data['Month'], channel_data['Revenue'],
             marker='o', label=channel, color=colors[i], linewidth=2)
ax1.set_title('Monthly Revenue by Channel', fontweight='bold')
ax1.set_xlabel('Month')
ax1.set_ylabel('Revenue ($)')
ax1.legend(fontsize=8)
ax1.tick_params(axis='x', rotation=45)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

# 2. ROI by Channel (bar chart)
ax2 = axes[0, 1]
roi_data = channel_summary['Avg_ROI'].sort_values(ascending=False)
bars = ax2.bar(roi_data.index, roi_data.values, color=colors, edgecolor='white', linewidth=0.5)
ax2.set_title('Average ROI by Channel', fontweight='bold')
ax2.set_ylabel('ROI (%)')
ax2.set_xlabel('Channel')
for bar, val in zip(bars, roi_data.values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
             f'{val:.1f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

# 3. CTR Heatmap by Channel and Month
ax3 = axes[1, 0]
pivot_ctr = df.pivot_table(values='CTR', index='Channel', columns=df['Month'].dt.strftime('%b'))
sns.heatmap(pivot_ctr, ax=ax3, cmap='Blues', annot=True, fmt='.1f',
            linewidths=0.5, cbar_kws={'label': 'CTR (%)'})
ax3.set_title('Click-Through Rate Heatmap (%)', fontweight='bold')
ax3.set_xlabel('Month')
ax3.tick_params(axis='x', rotation=45)

# 4. Spend vs Revenue scatter
ax4 = axes[1, 1]
for i, channel in enumerate(channels):
    channel_data = df[df['Channel'] == channel]
    ax4.scatter(channel_data['Spend'], channel_data['Revenue'],
                label=channel, color=colors[i], alpha=0.7, s=60)
ax4.set_title('Spend vs Revenue by Channel', fontweight='bold')
ax4.set_xlabel('Spend ($)')
ax4.set_ylabel('Revenue ($)')
ax4.legend(fontsize=8)
ax4.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax4.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))

plt.tight_layout()
plt.savefig('campaign_dashboard.png', dpi=150, bbox_inches='tight')
print("\n✅ Dashboard saved as campaign_dashboard.png")

# ── INSIGHTS & RECOMMENDATIONS ──────────────────────────────────────────────
print("\n💡 KEY INSIGHTS & RECOMMENDATIONS")
print("-" * 40)
high_roi_channels = channel_summary[channel_summary['Avg_ROI'] > overall_roi].index.tolist()
print(f"1. Channels outperforming average ROI ({overall_roi:.1f}%): {', '.join(high_roi_channels)}")

best_ctr_channel = df.groupby('Channel')['CTR'].mean().idxmax()
print(f"2. Highest average CTR: {best_ctr_channel} ({df.groupby('Channel')['CTR'].mean().max():.2f}%)")

monthly_trend = df.groupby('Month')['Revenue'].sum()
growth = (monthly_trend.iloc[-1] - monthly_trend.iloc[0]) / monthly_trend.iloc[0] * 100
print(f"3. Revenue growth Jan to Dec 2024: {growth:.1f}%")
print(f"4. Recommended budget reallocation: Increase spend on {best_channel}")
print(f"5. Monitor and optimise campaigns with ROI below {overall_roi:.1f}%")

print("\n✅ Analysis complete.")
