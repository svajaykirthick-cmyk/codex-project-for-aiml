import Image from "next/image";

export function SecureImage({ src, alt }: { src: string; alt: string }) {
  return <Image src={src} alt={alt} width={800} height={500} className="h-auto w-full rounded" />;
}
