import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Cloudflare serves plain files: the build writes the finished site to `out`.
  // Response headers live in public/_headers, because there is no server to add them.
  output: "export",
  allowedDevOrigins: ["127.0.0.1"],
  poweredByHeader: false,
  images: {
    // Images are encoded ahead of time by scripts/build-images.mjs.
    loader: "custom",
    loaderFile: "./lib/image-loader.ts",
    deviceSizes: [640, 828, 1200, 1600, 2048, 2560, 3840],
    imageSizes: [384],
  },
  experimental: {
    // One small stylesheet: sending it inside the page saves a round trip.
    inlineCss: true,
  },
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
