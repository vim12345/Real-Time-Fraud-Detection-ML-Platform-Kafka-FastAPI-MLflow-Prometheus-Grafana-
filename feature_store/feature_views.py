
# Feast Feature Store Example

from feast import FeatureView, Field
from feast.types import Float32
from datetime import timedelta

transaction_features = FeatureView(
 name="transaction_features",
 entities=["user_id"],
 ttl=timedelta(days=1),
 schema=[
  Field(name="avg_spend",dtype=Float32),
  Field(name="transaction_velocity",dtype=Float32),
  Field(name="location_risk",dtype=Float32)
 ],
 online=True
)
