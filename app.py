import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import random  # For simulation purposes

# Simulate database metrics
def get_simulated_metrics():
    return {
        "slow_queries": [
            {"query": "SELECT * FROM large_table", "duration": random.randint(6, 30), "plan": "Index Scan"},
            {"query": "JOIN on users and orders", "duration": random.randint(5, 25), "plan": "Hash Join"},
        ],
        "missing_indexes": ["IX_Orders_CustomerID", "IX_Users_LastLogin"],
        "index_fragmentation": {"TableA": 45, "TableB": 15},
        "replication_lag": random.randint(0, 60),
        "disk_usage": random.randint(60, 95),
        "top_waits": ["PAGEIOLATCH", "CXPACKET", "LCK_M_X"],
        "backup_status": "Successful" if random.random() > 0.1 else "Failed"
    }

st.title("DBA-AI: Autonomous Database Administration Agent")
st.markdown("**Zero Downtime Production DB Management**")

metrics = get_simulated_metrics()

# Performance Monitoring
st.header("Performance Monitoring")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Slow Queries (>5s)")
    for q in metrics["slow_queries"]:
        st.write(f"**{q['query']}** - {q['duration']}s ({q['plan']})")
        if st.button(f"Optimize {q['query'][:20]}...", key=q['query']):
            st.success("Optimized query: Added index. Estimated 70% faster!")

with col2:
    st.subheader("Missing Indexes")
    for idx in metrics["missing_indexes"]:
        st.write(f"🔍 {idx}")

# Index & Stats
st.subheader("Index Fragmentation")
for table, frag in metrics["index_fragmentation"].items():
    if frag > 30:
        st.error(f"{table}: {frag}% - Rebuild scheduled")
    elif frag > 10:
        st.warning(f"{table}: {frag}% - Reorganize recommended")

# Availability
st.header("Availability & Health")
st.metric("Replication Lag", f"{metrics['replication_lag']}s", 
          "ALERT" if metrics['replication_lag'] > 30 else "Healthy")
st.metric("Disk Usage", f"{metrics['disk_usage']}%", 
          "CRITICAL" if metrics['disk_usage'] > 85 else "OK")

st.subheader("Backup Status")
st.success(metrics["backup_status"])

# Daily Report
st.header("Daily DBA Report")
report = pd.DataFrame({
    "Metric": ["Top Waits", "Slow Queries", "Backup"],
    "Status": [", ".join(metrics["top_waits"]), len(metrics["slow_queries"]), metrics["backup_status"]]
})
st.dataframe(report)

st.info("Simulated environment. In production, connect to real DB using SQLAlchemy + connection string.")