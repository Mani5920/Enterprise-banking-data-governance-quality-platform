select * from (
 values
 ('DQ001','account_id_not_null','Critical'),
 ('DQ002','account_id_unique','Critical'),
 ('DQ003','status_valid','High'),
 ('DQ004','currency_valid','High')
) as t(rule_id, rule_name, severity)
