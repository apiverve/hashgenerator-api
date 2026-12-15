using System;
using System.Collections.Generic;
using System.Text;
using Newtonsoft.Json;

namespace APIVerve.API.HashGenerator
{
    /// <summary>
    /// Query options for the Hash Generator API
    /// </summary>
    public class HashGeneratorQueryOptions
    {
        /// <summary>
        /// Text to hash
        /// </summary>
        [JsonProperty("text")]
        public string Text { get; set; }

        /// <summary>
        /// Comma-separated list of algorithms, or 'all' for md5, sha1, sha256, sha384, sha512, blake2b512 and blake2s256. sha224, sha3-256, sha3-512, ripemd160 and crc32 (a checksum, not a cryptographic hash) are returned only when named. Hyphenated spellings such as SHA-256 and RIPEMD-160 are accepted
        /// </summary>
        [JsonProperty("algorithms")]
        public string Algorithms { get; set; }
    }
}
