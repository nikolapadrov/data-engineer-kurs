-- SQL
SELECT z.region AS grad, 
COUNT(*) AS broj_dostava  
FROM workspace.source.dostave d                     
JOIN workspace.source.zone_dostave z               
  ON d.pickup_location_id = z.location_id           
GROUP BY z.region                                   
ORDER BY broj_dostava DESC         