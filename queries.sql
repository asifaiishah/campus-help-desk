-- Q1: Which devices need repair, and who or where are they assigned to?
SELECT device_id, device_type, assigned_to
FROM devices
WHERE status = 'Repair';

-- Q2: How many devices of each type does the lab have?
SELECT device_type, COUNT(*) AS total
FROM devices
GROUP BY device_type
ORDER BY total DESC, device_type;

-- Q3: Which active laptops are in use, and who has them?
SELECT device_id, assigned_to
FROM devices
WHERE device_type = 'Laptop' AND status = 'Active';
