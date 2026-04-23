SELECT 
    title,
    REPLACE(author, 'By ', '') AS author_bersih
FROM scrp_berita;

SELECT 
    REPLACE(author, 'By ', '') AS author_bersih,
    COUNT(*) AS jumlah
FROM scrp_berita
GROUP BY author_bersih
ORDER BY jumlah DESC
LIMIT 3;

SELECT *
FROM scrp_berita
WHERE 
    title LIKE '%AI%' OR description LIKE '%AI%' OR
    title LIKE '%Climate%' OR description LIKE '%Climate%' OR
    title LIKE '%Security%' OR description LIKE '%Security%';

