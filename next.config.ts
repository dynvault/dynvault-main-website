import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  cacheComponents: true,
  partialPrefetching: true,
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
  async headers() {
    return [
      {
        // File names change with their content, so they never go stale.
        source: "/media/:path*",
        headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }],
      },
    ];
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
