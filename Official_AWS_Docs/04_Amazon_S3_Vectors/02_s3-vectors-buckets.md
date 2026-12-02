# Vector buckets - Amazon Simple Storage Service

- **Source URL:** https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets.html
- **Crawled Date:** 2026-12-03

---

# Vector buckets

Vector buckets are a type of Amazon S3 bucket designed specifically for storing and querying vector data. Vector buckets use dedicated APIs to manage vector data efficiently and reduce costs of upload, storing, and querying vector embeddings. Vector buckets provide the foundation for organizing your vector data into indexes, enabling you to perform similarity searches across large datasets while benefiting from the availability, durability, scalability, and cost-effectiveness of Amazon S3.

Vector buckets are optimized for long-term vector storage with sub-second search times. You can perform similarity queries on your vector data and optionally attach metadata to filter queries based on specific conditions such as dates, categories, or user preferences.

Each vector bucket has a unique Amazon Resource Name (ARN) and resource policy attached to it. The ARNs of vector buckets follow the following format:

```
arn:aws:s3vectors:Region:OwnerAccountID:bucket/bucket-name
```

Within a vector bucket, you create vector indexes to store and query your data. Each vector bucket exists within a specific AWS Region and you can create multiple vector indexes inside a vector bucket. Vector buckets support security and access control mechanisms, including IAM identity-based policies and bucket policies. You can use bucket policies to grant or restrict access to specific indexes within your vector bucket.

Key characteristics of vector buckets:

-  Purpose-built for vector storage and similarity search operations.
-  Strongly consistent writes ensure that the vector data is immediately accessible.
-  Automatic optimization of vector data for best price-performance as datasets scale.

For more information about vector index limits per bucket and other limitations, see [Limitations and restrictions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-limitations.html).

## Topics

- [Vector bucket naming rules](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-naming.html)
- [Creating a vector bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-create.html)
- [Listing vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-list.html)
- [Viewing vector bucket attributes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-details.html)
- [Deleting an empty vector bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-buckets-delete.html)
- [Managing vector bucket policies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-bucket-policy.html)
- [Using tags with S3 vector buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-vectors-tags.html)
