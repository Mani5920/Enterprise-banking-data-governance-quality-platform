select
  cast(account_id as bigint) as account_id,
  cast(customer_id as bigint) as customer_id,
  cast(balance as numeric(18,2)) as balance,
  upper(currency) as currency,
  upper(status) as status
from {{ source('banking','accounts') }}
