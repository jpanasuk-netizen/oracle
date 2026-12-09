# AWS DEPLOYMENT — all 4 websites LIVE (2026-09-06)

Account: 309487860536 (jpanasuk) · profile "jpanasuk" · us-east-1

## Live URLs (HTTPS via CloudFront)
| Site | CloudFront URL | Status |
|---|---|---|
| generatorsizer | https://d1hzus00o1dt47.cloudfront.net/ | 200 |
| solarsizer | https://d1dfe5ccfrm1fp.cloudfront.net/ | 200 |
| weldingcalc | https://db74g4he2ii7a.cloudfront.net/ | 200 |
| bloomer-demos | https://d29u3wc8zqg18i.cloudfront.net/ | 200 |

## Also live (HTTP, S3 website endpoints)
http://{site}.jpanasuk.net.s3-website-us-east-1.amazonaws.com/

## Config
- S3 buckets: {site}.jpanasuk.net, public-read via bucket policy (per-bucket Public Access Block disabled)
- CloudFront: CustomOrigin -> S3 website endpoint, redirect-to-https, compression ON, CachingOptimized policy
- weldingcalc source was rebuilt from the live github.io (local copy missing)

## Update procedure (any site)
aws s3 sync <site dir> s3://{bucket}/ --profile jpanasuk
(CloudFront caches ~24h default; use --invalidate to force refresh: aws cloudfront create-invalidation --distribution-id <id> --paths "/*")

## DNS next step (optional, Jeremy-gated)
Custom domains (e.g. generatorsizer.com when purchased) point via Route 53/CNAME to the CloudFront URLs above.

## Cost guardrail
Free tier: CloudFront 1TB out/mo + 10M requests, S3 5GB/5k requests. Set billing alarm before scaling.
