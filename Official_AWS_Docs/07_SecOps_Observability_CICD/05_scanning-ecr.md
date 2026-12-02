# Scanning Amazon Elastic Container Registry container images with Amazon Inspector - Amazon Inspector

- **Source URL:** https://docs.aws.amazon.com/inspector/latest/user/scanning-ecr.html
- **Crawled Date:** 2026-12-03

---

# Scanning Amazon Elastic Container Registry container images with Amazon Inspector

 Amazon Inspector scans container images stored in Amazon Elastic Container Registry for software vulnerabilities to generate [package vulnerability findings](https://docs.aws.amazon.com/). When you activate Amazon ECR scanning, you set Amazon Inspector as the preferred scanning service for your private registry.

> Note

 Amazon ECR uses a registry policy to grant permissions to an AWS principal. This principal has the required permissions to call Amazon Inspector APIs for scanning. When setting the scope of your registry policy, you must not add the `ecr:*` action or `PutRegistryScanningConfiguration` in `deny`. This results in errors at the registry level when enabling and disabling scanning for Amazon ECR.

 With basic scanning, you can configure your repositories to scan on push or perform manual scans. With enhanced scanning, you scan for operating system and programming language package vulnerabilities at the registry level. For a side-by-side comparison of the differences between basic and enhanced scanning, see the [Amazon Inspector FAQ](https://aws.amazon.com/inspector/faqs/).

> Note

 Basic scanning is provided and billed through Amazon ECR. For more information, see [Amazon Elastic Container Registry pricing](https://aws.amazon.com/ecr/pricing/). Enhanced scanning is provided and billed through Amazon Inspector. For more information, see [Amazon Inspector pricing](https://aws.amazon.com/inspector/pricing/).

 For information about how to activate Amazon ECR scanning, see [Activating a scan type](https://docs.aws.amazon.com/inspector/latest/user/activate-scans.html). For information about how to view findings, see [Viewing Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-locating-analyzing.html). For information about how to view findings within Amazon ECR at the image level, see [Image scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html) in the *Amazon Elastic Container Registry User Guide*. You can manage findings using AWS services not available for basic scanning, like [AWS Security Hub CSPM and Amazon EventBridge](https://docs.aws.amazon.com/inspector/latest/user/integrations.html).

 You can view the scan configuration for each repository in Amazon Inspector through coverage pages and APIs. However, the configuration settings for basic scanning versus continuous scanning can only be modified in Amazon ECR. Amazon Inspector provides visibility into these settings but does not offer direct modification capabilities. For more information, see [Scan images for software vulnerabilities in Amazon ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning.html) in the *Amazon ECR User Guide*.

 This section provides information about Amazon ECR scanning and describes how to configure enhanced scanning for Amazon ECR repositories.

## Scan behaviors for Amazon ECR scanning

 When you first activate Amazon ECR scanning, Amazon Inspector detects images pushed within the last 7 days. Amazon Inspector then scans the images and sets the scan statuses to `ACTIVE`. Amazon Inspector only scans images active in ECR (`imageStatus` field is `ACTIVE`). Images with Archived status in ECR (`imageStatus` field is `ARCHIVED`) are not scanned by Amazon Inspector.

 If you enable continuous scanning, Amazon Inspector monitors your images as long as you push them within 7 days (by default), their last-in-use date is within 7 days (by default), or Amazon Inspector scans them within the configured re-scan duration. The default re-scan durations depend on when you activated Amazon ECR scanning for your account.

| When Amazon ECR scanning was activated | Image push date duration | Image re-scan duration | Re-scan based on |
| --- | --- | --- | --- |
| On or after October 15, 2026 | 7 days | 7 days | Last in use date |
| May 16, 2024–October 14, 2026 | 14 days | 14 days | Last in use date |
| Before May 16, 2024 | 90 days | 90 days | Last pull date |

 For more information, see [Configuring the Amazon ECR re-scan duration](https://docs.aws.amazon.com/inspector/latest/user/scanning_resources_configure_duration_setting_ecr.html).

For continuous scanning, Amazon Inspector initiates new vulnerability scans of container images in the following situations:

-  Whenever a new container image is pushed.
-  Whenever Amazon Inspector adds a new common vulnerabilities and exposures (CVE) item to its database, and that CVE is relevant to that container image (continuous scanning only).
-  Whenever a container image is transitioned from archived to active in ECR.

If you configure your repository for on push scanning, images are only scanned when you push them.

You can check when a container image was last checked for vulnerabilities from the **Container images** tab on the **Account management** page or by using the [ListCoverage](https://docs.aws.amazon.com/inspector/v2/APIReference/API_ListCoverage.html) API. Amazon Inspector updates the **Last scanned at** field of an Amazon ECR image in response to the following events:

-  When Amazon Inspector completes an initial scan of a container image.
-  When Amazon Inspector re-scans a container image because a new common vulnerabilities and exposures (CVE) item that impacts that container image was added to the Amazon Inspector database.

### Archived ECR container images

 Amazon Inspector does not scan container images archived in ECR (`imageStatus` is `ARCHIVED`). When an active image in ECR is transitioned to archived, Amazon Inspector automatically closes findings and then deletes the findings after 3 days. If an archived container image is transitioned to active in ECR, Amazon Inspector triggers a new scan.

## Mapping container images to running containers

 Amazon Inspector provides comprehensive container security management by mapping container images to running containers across Amazon Elastic Container Service (Amazon ECS) and Amazon Elastic Kubernetes Service (Amazon EKS). These mappings provide insights into vulnerabilities for images on running containers.

> Note

 The managed policy `AWSReadOnlyAccess` alone does not provide sufficient permissions to view the mapping between Amazon ECR images and running containers. You need both the `AWSReadOnlyAccess` and `AWSInspector2ReadOnlyAccess` managed policies to view container image mapping information.

 You can prioritize remediation efforts based on operational risks and maintain security coverage across the entire container ecosystem. You can view how many container images are currently in use and which container images were last used on an Amazon ECS or Amazon EKS cluster in the past 24 hours. You can also view how many Amazon ECS tasks and Amazon EKS pods are deployed. This information can be found in the Amazon Inspector console on the details screen for container image findings and with the `ecrImageInUseCount` and `ecrImageLastInUseAt` filters for the [`FilterCriteria`](https://docs.aws.amazon.com/inspector/v2/APIReference/API_FilterCriteria.html) data type. For new container images or accounts, it can take up to 36 hours for data to be available. Afterwards, this data is updated once every 24 hours. For more information, see [Viewing Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-locating-analyzing.html) and [Viewing details for Amazon Inspector findings](https://docs.aws.amazon.com/inspector/latest/user/findings-understanding-details.html).

> Note

 This data is automatically sent to Amazon ECR findings when you activate Amazon ECR scanning and configure your repository for continuous scanning. Continuous scanning must be configured at the Amazon ECR repository level. For more information, see [Enhanced scanning](https://docs.aws.amazon.com/AmazonECR/latest/userguide/image-scanning-enhanced.html) in the *Amazon Elastic Container Registry User Guide*.

 You can also [re-scan container images](https://docs.aws.amazon.com/inspector/latest/user/scanning_resources_configure_duration_setting_ecr.html) from clusters based on their last-in-use date.

 This feature is also supported on Fargate with Amazon ECS and Amazon EKS.

## Supported operating systems and media types

 For information about supported operating systems, see [Supported operating systems: Amazon ECR scanning with Amazon Inspector](https://docs.aws.amazon.com/inspector/latest/user/supported.html#supported-os-ecr).

 Amazon Inspector scans of Amazon ECR repositories cover the following supported media types:

#### Image manifest

-   `"application/vnd.oci.image.manifest.v1+json"`
-   `"application/vnd.docker.distribution.manifest.v2+json"`

#### Image configuration

-   `"application/vnd.docker.container.image.v1+json"`
-   `"application/vnd.oci.image.config.v1+json"`

#### Image layers

-   `"application/vnd.docker.image.rootfs.diff.tar"`
-   `"application/vnd.docker.image.rootfs.diff.tar.gzip"`
-   `"application/vnd.docker.image.rootfs.foreign.diff.tar.gzip"`
-   `"application/vnd.oci.image.layer.v1.tar"`
-   `"application/vnd.oci.image.layer.v1.tar+gzip"`
-   `"application/vnd.oci.image.layer.v1.tar+zstd"`
-   `"application/vnd.oci.image.layer.nondistributable.v1.tar"`
-   `"application/vnd.oci.image.layer.nondistributable.v1.tar+gzip"`

> Note

 Amazon Inspector does not support the `"application/vnd.docker.distribution.manifest.list.v2+json"` media type for the scanning of Amazon ECR repositories.
