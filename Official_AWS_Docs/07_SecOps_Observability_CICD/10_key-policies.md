# Key policies in AWS KMS

- **Source URL:** https://docs.aws.amazon.com/kms/latest/developerguide/key-policies.html
- **Crawled Date:** 2026-12-03

---

# Key policies in AWS KMS

A key policy is a resource policy for an AWS KMS key. Key policies are the primary way to control access to KMS keys. Every KMS key has a `default` key policy. The statements in the key policies determine who has permission to use the KMS key and how they can use it. You can also use [IAM policies](https://docs.aws.amazon.com/kms/latest/developerguide/iam-policies.html) and [grants](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) to control access to the KMS key, but every KMS key must have a key policy.

A KMS key that you share through AWS Resource Access Manager (AWS RAM) has its own key policy named `AWS_RAM`, which AWS RAM creates and manages. For more information about sharing KMS keys through AWS RAM, see [Sharing KMS keys with AWS RAM](https://docs.aws.amazon.com/kms/latest/developerguide/key-sharing-ram.html).

No AWS principal, including the account root user or key creator, has any permissions to a KMS key unless they are explicitly allowed, and never denied, in a key policy, IAM policy, or grant.

Unless the key policy explicitly allows it, you cannot use IAM policies to *allow* access to a KMS key. Without permission from the key policy, IAM policies that allow permissions have no effect. (You can use an IAM policy to *deny* a permission to a KMS key without permission from a key policy.) The default key policy enables IAM policies. To enable IAM policies in your key policy, add the policy statement described in [Allows access to the AWS account and enables IAM policies](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#key-policy-default-allow-root-enable-iam).

Unlike IAM policies, which are global, key policies are Regional. A key policy controls access only to a KMS key in the same Region. It has no effect on KMS keys in other Regions.

## Topics

- [Creating a key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-overview.html)
- [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html)
- [View a key policies](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-viewing.html)
- [Change a key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-modifying.html)
- [Permissions for AWS services](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-services.html)
